"""
Translation API Router
Exposes endpoints for text and voice translation using IndicTrans2.
"""

import logging
from typing import Optional

from fastapi import APIRouter, File, Form, HTTPException, UploadFile
from pydantic import BaseModel

from open_webui.services.translation import get_translation_service, LANG_CODE_MAP
from open_webui.services.voice_pipeline import get_voice_pipeline

log = logging.getLogger(__name__)
router = APIRouter()


# ─── Request / Response Models ───────────────────────────────────────────────


class TranslateTextRequest(BaseModel):
    text: str
    source_lang: str
    target_lang: str


class TranslateTextResponse(BaseModel):
    source_text: str
    source_lang: str
    source_lang_name: str
    translated_text: str
    target_lang: str
    target_lang_name: str
    timings: dict


class VoiceTranslateResponse(BaseModel):
    source_text: str
    source_lang: str
    source_lang_name: str
    translated_text: str
    target_lang: str
    target_lang_name: str
    timings: dict
    error: Optional[str] = None


class LanguageInfo(BaseModel):
    name: str
    code: str


# ─── Endpoints ───────────────────────────────────────────────────────────────


@router.get("/languages")
async def get_supported_languages() -> list[LanguageInfo]:
    """Return list of supported languages for translation."""
    return [
        LanguageInfo(name=name.replace("_", " ").title(), code=code)
        for name, code in LANG_CODE_MAP.items()
    ]


@router.post("/text", response_model=TranslateTextResponse)
async def translate_text(request: TranslateTextRequest):
    """
    Translate text between any supported Indian language pair.

    Example:
        POST /api/translation/text
        {
            "text": "मुझे अस्पताल जाना है",
            "source_lang": "hindi",
            "target_lang": "tamil"
        }
    """
    try:
        pipeline = get_voice_pipeline()
        result = pipeline.translate_text(
            text=request.text,
            source_lang=request.source_lang,
            target_lang=request.target_lang,
        )
        return TranslateTextResponse(**result)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        log.error(f"Translation error: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Translation failed: {str(e)}")


@router.post("/voice", response_model=VoiceTranslateResponse)
async def translate_voice(
    file: UploadFile = File(...),
    target_lang: str = Form(...),
    source_lang: Optional[str] = Form(None),
):
    """
    Translate voice audio to text in another language.

    Flow: Audio → STT (Whisper) → Translation (IndicTrans2) → Translated text

    The translated text can then be sent to /api/audio/speech for TTS.

    Args:
        file: Audio file (wav, mp3, webm, etc.)
        target_lang: Target language name or code (e.g., 'tamil', 'tam_Taml')
        source_lang: Optional source language hint (auto-detected if omitted)
    """
    try:
        audio_bytes = await file.read()
        ext = "." + (file.filename.rsplit(".", 1)[-1] if file.filename else "wav")

        pipeline = get_voice_pipeline()
        result = pipeline.process_audio(
            audio_bytes=audio_bytes,
            target_lang=target_lang,
            source_lang=source_lang,
            file_ext=ext,
        )
        return VoiceTranslateResponse(**result)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        log.error(f"Voice translation error: {e}", exc_info=True)
        raise HTTPException(
            status_code=500, detail=f"Voice translation failed: {str(e)}"
        )


@router.post("/preload")
async def preload_models():
    """
    Pre-load all translation models into memory.
    Call this once at startup to avoid cold-start latency.
    """
    try:
        service = get_translation_service()
        service.load_all_models()
        return {"status": "ok", "message": "All IndicTrans2 models loaded"}
    except Exception as e:
        log.error(f"Model preload error: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Preload failed: {str(e)}")
