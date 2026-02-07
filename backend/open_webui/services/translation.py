"""
IndicTrans2 Translation Service
Supports all 22 scheduled Indian languages + English.
Uses AI4Bharat's IndicTrans2 models for high-quality translation.
"""

import logging
import threading
from typing import Optional

import torch
from transformers import AutoModelForSeq2SeqLM, AutoTokenizer
from IndicTransToolkit import IndicProcessor

log = logging.getLogger(__name__)

# IndicTrans2 language codes (BCP-47 style used by the model)
LANG_CODE_MAP = {
    "english": "eng_Latn",
    "assamese": "asm_Beng",
    "bengali": "ben_Beng",
    "bodo": "brx_Deva",
    "dogri": "doi_Deva",
    "gujarati": "guj_Gujr",
    "hindi": "hin_Deva",
    "kannada": "kan_Knda",
    "kashmiri_arab": "kas_Arab",
    "kashmiri_deva": "kas_Deva",
    "konkani": "gom_Deva",
    "maithili": "mai_Deva",
    "malayalam": "mal_Mlym",
    "manipuri_beng": "mni_Beng",
    "manipuri_mtei": "mni_Mtei",
    "marathi": "mar_Deva",
    "nepali": "npi_Deva",
    "odia": "ory_Orya",
    "punjabi": "pan_Guru",
    "sanskrit": "san_Deva",
    "santali": "sat_Olck",
    "sindhi": "snd_Arab",
    "tamil": "tam_Taml",
    "telugu": "tel_Telu",
    "urdu": "urd_Arab",
}

# Reverse map for display
LANG_DISPLAY_MAP = {v: k.replace("_", " ").title() for k, v in LANG_CODE_MAP.items()}

# Model identifiers on HuggingFace
MODEL_EN_INDIC = "ai4bharat/indictrans2-en-indic-dist-200M"
MODEL_INDIC_EN = "ai4bharat/indictrans2-indic-en-dist-200M"
MODEL_INDIC_INDIC = "ai4bharat/indictrans2-indic-indic-dist-320M"

DEVICE = "cpu"  # MPS segfaults during IndicTrans2 inference; force CPU


class TranslationService:
    """Manages IndicTrans2 models for Indian language translation."""

    def __init__(self):
        self._models = {}
        self._tokenizers = {}
        self._processor = IndicProcessor(inference=True)
        self._lock = threading.Lock()
        self._loaded = False

    def _get_direction(self, src_lang: str, tgt_lang: str) -> str:
        """Determine which model to use based on language pair."""
        src_is_en = src_lang == "eng_Latn"
        tgt_is_en = tgt_lang == "eng_Latn"

        if src_is_en and not tgt_is_en:
            return "en-indic"
        elif not src_is_en and tgt_is_en:
            return "indic-en"
        elif not src_is_en and not tgt_is_en:
            return "indic-indic"
        else:
            raise ValueError("Cannot translate English to English")

    def _load_model(self, direction: str):
        """Load a model for the given direction if not already loaded."""
        if direction in self._models:
            return

        model_name = {
            "en-indic": MODEL_EN_INDIC,
            "indic-en": MODEL_INDIC_EN,
            "indic-indic": MODEL_INDIC_INDIC,
        }[direction]

        log.info(f"Loading IndicTrans2 model: {model_name} on {DEVICE}")
        tokenizer = AutoTokenizer.from_pretrained(model_name, trust_remote_code=True)
        model = AutoModelForSeq2SeqLM.from_pretrained(
            model_name, trust_remote_code=True
        )
        model = model.to(DEVICE)
        model.eval()

        self._tokenizers[direction] = tokenizer
        self._models[direction] = model
        log.info(f"IndicTrans2 model loaded: {direction}")

    def load_all_models(self):
        """Pre-load all three translation direction models."""
        with self._lock:
            if self._loaded:
                return
            for direction in ["en-indic", "indic-en", "indic-indic"]:
                self._load_model(direction)
            self._loaded = True
            log.info("All IndicTrans2 models loaded successfully")

    def get_supported_languages(self) -> dict:
        """Return supported languages with their codes."""
        return LANG_CODE_MAP

    def translate(
        self,
        texts: list[str],
        src_lang: str,
        tgt_lang: str,
    ) -> list[str]:
        """
        Translate a list of texts from src_lang to tgt_lang.

        Args:
            texts: List of strings to translate
            src_lang: Source language code (e.g., 'hin_Deva')
            tgt_lang: Target language code (e.g., 'tam_Taml')

        Returns:
            List of translated strings
        """
        if not texts:
            return []

        direction = self._get_direction(src_lang, tgt_lang)

        with self._lock:
            self._load_model(direction)

        model = self._models[direction]
        tokenizer = self._tokenizers[direction]

        # Preprocess with IndicProcessor
        preprocessed = self._processor.preprocess_batch(
            texts, src_lang=src_lang, tgt_lang=tgt_lang
        )

        # Tokenize
        inputs = tokenizer(
            preprocessed,
            truncation=True,
            padding="longest",
            max_length=256,
            return_tensors="pt",
        ).to(DEVICE)

        # Generate translation
        with torch.no_grad():
            generated = model.generate(
                **inputs,
                num_beams=5,
                num_return_sequences=1,
                max_length=256,
            )

        # Decode
        with tokenizer.as_target_tokenizer():
            decoded = tokenizer.batch_decode(
                generated, skip_special_tokens=True, clean_up_tokenization_spaces=True
            )

        # Postprocess with IndicProcessor
        translations = self._processor.postprocess_batch(
            decoded, lang=tgt_lang
        )

        return translations

    def translate_single(
        self, text: str, src_lang: str, tgt_lang: str
    ) -> str:
        """Translate a single text string."""
        results = self.translate([text], src_lang, tgt_lang)
        return results[0] if results else ""


# Singleton instance
_translation_service: Optional[TranslationService] = None


def get_translation_service() -> TranslationService:
    """Get or create the singleton TranslationService."""
    global _translation_service
    if _translation_service is None:
        _translation_service = TranslationService()
    return _translation_service
