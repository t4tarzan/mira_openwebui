"""
Voice Translation Pipeline
Orchestrates: STT (Whisper) → Translation (IndicTrans2) → TTS
Supports real-time voice-to-voice translation for Indian languages.
"""

import logging
import os
import tempfile
import time
from typing import Optional

from open_webui.services.stt import get_stt_service, WHISPER_TO_INDICTRANS
from open_webui.services.translation import get_translation_service, LANG_CODE_MAP

log = logging.getLogger(__name__)


class VoicePipeline:
    """
    End-to-end voice translation pipeline.

    Flow:
        Audio (source language) → STT → Text → Translation → Translated Text → TTS → Audio (target language)
    """

    def __init__(self):
        self._stt = get_stt_service()
        self._translator = get_translation_service()

    def process_audio(
        self,
        audio_bytes: bytes,
        target_lang: str,
        source_lang: Optional[str] = None,
        file_ext: str = ".wav",
    ) -> dict:
        """
        Process audio through the full pipeline: STT → Translate.
        TTS is handled separately on the frontend (Kokoro) or via /api/audio/speech.

        Args:
            audio_bytes: Raw audio bytes
            target_lang: Target language code (e.g., 'tamil', 'hindi', or 'tam_Taml')
            source_lang: Optional source language hint (auto-detected if None)
            file_ext: Audio file extension

        Returns:
            dict with:
                - source_text: Original transcription
                - source_lang: Detected source language
                - translated_text: Translated text
                - target_lang: Target language code
                - timings: Performance metrics
        """
        timings = {}

        # Resolve language codes
        tgt_code = self._resolve_lang_code(target_lang)
        src_hint = None
        if source_lang:
            src_hint = self._resolve_whisper_code(source_lang)

        # Step 1: STT
        t0 = time.time()
        stt_result = self._stt.transcribe_bytes(
            audio_bytes, file_ext=file_ext, language=src_hint
        )
        timings["stt_ms"] = int((time.time() - t0) * 1000)

        source_text = stt_result["text"]
        detected_lang = stt_result["language"]
        src_code = stt_result["indictrans_code"]

        if not source_text.strip():
            return {
                "source_text": "",
                "source_lang": detected_lang,
                "source_lang_name": stt_result["language_name"],
                "translated_text": "",
                "target_lang": tgt_code,
                "target_lang_name": self._lang_display(tgt_code),
                "timings": timings,
                "error": "No speech detected",
            }

        # Step 2: Translation (skip if same language)
        if src_code == tgt_code:
            translated_text = source_text
            timings["translation_ms"] = 0
        elif src_code is None:
            return {
                "source_text": source_text,
                "source_lang": detected_lang,
                "source_lang_name": stt_result["language_name"],
                "translated_text": "",
                "target_lang": tgt_code,
                "target_lang_name": self._lang_display(tgt_code),
                "timings": timings,
                "error": f"Unsupported source language for translation: {detected_lang}",
            }
        else:
            t1 = time.time()
            translated_text = self._translator.translate_single(
                source_text, src_code, tgt_code
            )
            timings["translation_ms"] = int((time.time() - t1) * 1000)

        timings["total_ms"] = sum(timings.values())

        return {
            "source_text": source_text,
            "source_lang": detected_lang,
            "source_lang_name": stt_result["language_name"],
            "translated_text": translated_text,
            "target_lang": tgt_code,
            "target_lang_name": self._lang_display(tgt_code),
            "timings": timings,
        }

    def translate_text(
        self,
        text: str,
        source_lang: str,
        target_lang: str,
    ) -> dict:
        """
        Translate text directly (no audio involved).

        Args:
            text: Text to translate
            source_lang: Source language (name or code)
            target_lang: Target language (name or code)

        Returns:
            dict with source_text, translated_text, timings
        """
        src_code = self._resolve_lang_code(source_lang)
        tgt_code = self._resolve_lang_code(target_lang)

        t0 = time.time()
        translated = self._translator.translate_single(text, src_code, tgt_code)
        elapsed = int((time.time() - t0) * 1000)

        return {
            "source_text": text,
            "source_lang": src_code,
            "source_lang_name": self._lang_display(src_code),
            "translated_text": translated,
            "target_lang": tgt_code,
            "target_lang_name": self._lang_display(tgt_code),
            "timings": {"translation_ms": elapsed},
        }

    def _resolve_lang_code(self, lang: str) -> str:
        """Resolve a language name or code to IndicTrans2 code."""
        # Already a valid code
        if lang in LANG_CODE_MAP.values():
            return lang
        # Try by name (lowercase)
        key = lang.lower().replace(" ", "_")
        if key in LANG_CODE_MAP:
            return LANG_CODE_MAP[key]
        # Try Whisper code
        if lang in WHISPER_TO_INDICTRANS:
            return WHISPER_TO_INDICTRANS[lang]
        raise ValueError(f"Unknown language: {lang}")

    def _resolve_whisper_code(self, lang: str) -> Optional[str]:
        """Resolve to a Whisper language code."""
        # Already a whisper code
        if lang in WHISPER_TO_INDICTRANS:
            return lang
        # Try by name
        reverse = {v: k for k, v in WHISPER_TO_INDICTRANS.items()}
        key = lang.lower().replace(" ", "_")
        if key in LANG_CODE_MAP:
            code = LANG_CODE_MAP[key]
            return reverse.get(code)
        return None

    def _lang_display(self, code: str) -> str:
        """Get display name for a language code."""
        from open_webui.services.translation import LANG_DISPLAY_MAP
        return LANG_DISPLAY_MAP.get(code, code)


# Singleton
_pipeline: Optional[VoicePipeline] = None


def get_voice_pipeline() -> VoicePipeline:
    """Get or create the singleton VoicePipeline."""
    global _pipeline
    if _pipeline is None:
        _pipeline = VoicePipeline()
    return _pipeline
