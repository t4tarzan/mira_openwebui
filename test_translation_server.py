"""
Standalone test server for the voice translation pipeline.
Run this to verify IndicTrans2 + Whisper work before integrating into Open WebUI.

Usage:
    python test_translation_server.py
    
Then test with:
    curl -X POST http://localhost:8899/translate \
        -H "Content-Type: application/json" \
        -d '{"text": "I need to go to the hospital", "source_lang": "english", "target_lang": "hindi"}'
"""

import logging
import sys
import time

logging.basicConfig(level=logging.INFO, stream=sys.stdout)
log = logging.getLogger(__name__)

from fastapi import FastAPI, File, Form, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import uvicorn

# Add backend to path so we can import our services
sys.path.insert(0, "backend")

from open_webui.services.translation import get_translation_service, LANG_CODE_MAP
from open_webui.services.stt import get_stt_service, WHISPER_TO_INDICTRANS
from open_webui.services.voice_pipeline import get_voice_pipeline

app = FastAPI(title="Indian Language Translation API - Test Server")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])


class TranslateRequest(BaseModel):
    text: str
    source_lang: str
    target_lang: str


@app.get("/")
async def root():
    return {
        "status": "running",
        "service": "Indian Language Voice Translation Pipeline",
        "supported_languages": list(LANG_CODE_MAP.keys()),
    }


@app.get("/languages")
async def languages():
    return [
        {"name": name.replace("_", " ").title(), "code": code}
        for name, code in LANG_CODE_MAP.items()
    ]


@app.post("/translate")
async def translate(req: TranslateRequest):
    pipeline = get_voice_pipeline()
    result = pipeline.translate_text(req.text, req.source_lang, req.target_lang)
    return result


@app.post("/voice-translate")
async def voice_translate(
    file: UploadFile = File(...),
    target_lang: str = Form(...),
    source_lang: Optional[str] = Form(None),
):
    audio_bytes = await file.read()
    ext = "." + (file.filename.rsplit(".", 1)[-1] if file.filename else "wav")
    pipeline = get_voice_pipeline()
    result = pipeline.process_audio(
        audio_bytes=audio_bytes,
        target_lang=target_lang,
        source_lang=source_lang,
        file_ext=ext,
    )
    return result


@app.post("/preload")
async def preload():
    """Pre-load all models."""
    t0 = time.time()
    service = get_translation_service()
    service.load_all_models()
    elapsed = time.time() - t0
    return {"status": "ok", "load_time_seconds": round(elapsed, 2)}


if __name__ == "__main__":
    log.info("Starting test translation server on http://localhost:8899")
    log.info("Pre-loading translation models...")
    uvicorn.run(app, host="0.0.0.0", port=8899)
