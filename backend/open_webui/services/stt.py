"""
Speech-to-Text Service using faster-whisper.
Optimized for Indian languages with auto language detection.
"""

import logging
import os
import tempfile
import threading
from typing import Optional

from faster_whisper import WhisperModel

log = logging.getLogger(__name__)

# Whisper language codes for Indian languages
WHISPER_INDIC_LANGS = {
    "hi": "hindi",
    "ta": "tamil",
    "te": "telugu",
    "bn": "bengali",
    "gu": "gujarati",
    "kn": "kannada",
    "ml": "malayalam",
    "mr": "marathi",
    "pa": "punjabi",
    "ur": "urdu",
    "ne": "nepali",
    "sa": "sanskrit",
    "as": "assamese",
    "or": "odia",
    "sd": "sindhi",
    "en": "english",
}

# Map Whisper language codes to IndicTrans2 language codes
WHISPER_TO_INDICTRANS = {
    "hi": "hin_Deva",
    "ta": "tam_Taml",
    "te": "tel_Telu",
    "bn": "ben_Beng",
    "gu": "guj_Gujr",
    "kn": "kan_Knda",
    "ml": "mal_Mlym",
    "mr": "mar_Deva",
    "pa": "pan_Guru",
    "ur": "urd_Arab",
    "ne": "npi_Deva",
    "sa": "san_Deva",
    "as": "asm_Beng",
    "or": "ory_Orya",
    "sd": "snd_Arab",
    "en": "eng_Latn",
}

# Default Whisper model — medium is a good balance for M2 Pro
DEFAULT_MODEL_SIZE = "medium"


class STTService:
    """Speech-to-Text using faster-whisper, optimized for Indian languages."""

    def __init__(self, model_size: str = DEFAULT_MODEL_SIZE):
        self._model_size = model_size
        self._model: Optional[WhisperModel] = None
        self._lock = threading.Lock()

    def _load_model(self):
        """Load the Whisper model if not already loaded."""
        if self._model is not None:
            return

        log.info(f"Loading Whisper model: {self._model_size}")
        self._model = WhisperModel(
            self._model_size,
            device="cpu",  # faster-whisper uses CPU on macOS (no CUDA)
            compute_type="int8",  # Efficient on Apple Silicon
        )
        log.info(f"Whisper model loaded: {self._model_size}")

    def transcribe(
        self,
        audio_path: str,
        language: Optional[str] = None,
        detect_language: bool = True,
    ) -> dict:
        """
        Transcribe audio file to text.

        Args:
            audio_path: Path to audio file
            language: Optional language code (e.g., 'hi' for Hindi).
                      If None and detect_language=True, auto-detects.
            detect_language: Whether to auto-detect language

        Returns:
            dict with keys:
                - text: Full transcription text
                - language: Detected/specified language code
                - language_name: Human-readable language name
                - indictrans_code: IndicTrans2 language code for translation
                - segments: List of segment dicts with start, end, text
        """
        with self._lock:
            self._load_model()

        transcribe_kwargs = {
            "vad_filter": True,
            "vad_parameters": {"min_silence_duration_ms": 500},
        }

        if language:
            transcribe_kwargs["language"] = language

        segments_iter, info = self._model.transcribe(audio_path, **transcribe_kwargs)

        detected_lang = info.language
        lang_name = WHISPER_INDIC_LANGS.get(detected_lang, detected_lang)
        indictrans_code = WHISPER_TO_INDICTRANS.get(detected_lang, None)

        segments = []
        full_text_parts = []
        for segment in segments_iter:
            segments.append({
                "start": segment.start,
                "end": segment.end,
                "text": segment.text.strip(),
            })
            full_text_parts.append(segment.text.strip())

        full_text = " ".join(full_text_parts)

        return {
            "text": full_text,
            "language": detected_lang,
            "language_name": lang_name,
            "indictrans_code": indictrans_code,
            "language_probability": info.language_probability,
            "segments": segments,
        }

    def transcribe_bytes(
        self,
        audio_bytes: bytes,
        file_ext: str = ".wav",
        language: Optional[str] = None,
    ) -> dict:
        """Transcribe from audio bytes (e.g., from a file upload)."""
        with tempfile.NamedTemporaryFile(suffix=file_ext, delete=False) as f:
            f.write(audio_bytes)
            tmp_path = f.name

        try:
            return self.transcribe(tmp_path, language=language)
        finally:
            os.unlink(tmp_path)


# Singleton
_stt_service: Optional[STTService] = None


def get_stt_service(model_size: str = DEFAULT_MODEL_SIZE) -> STTService:
    """Get or create the singleton STTService."""
    global _stt_service
    if _stt_service is None:
        _stt_service = STTService(model_size=model_size)
    return _stt_service
