"""
MIRA Unified API Server
Standalone FastAPI server for the MIRA frontend.
Integrates: Auth, Chat CRUD, Translation (IndicTrans2), Audio (STT/TTS),
Topics/Explore, Students, WebSocket, LLM (LM Studio).

Run: python mira_api_server.py
"""

import os
import uuid
import json
import logging
import hashlib
from datetime import datetime, timedelta
from typing import Optional
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, Depends, UploadFile, File, Form, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, StreamingResponse
from pydantic import BaseModel
import sqlite3
import httpx

log = logging.getLogger("mira")
logging.basicConfig(level=logging.INFO)

DB_PATH = "backend/data/mira_app.db"
LM_STUDIO_URL = os.getenv("LM_STUDIO_URL", "http://localhost:1234")

# ─── Database Setup ──────────────────────────────────────────────────────────

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("PRAGMA foreign_keys=ON")
    return conn

def init_db():
    conn = get_db()
    conn.executescript("""
        CREATE TABLE IF NOT EXISTS mira_users (
            id TEXT PRIMARY KEY,
            email TEXT UNIQUE NOT NULL,
            name TEXT NOT NULL,
            password_hash TEXT NOT NULL,
            avatar_url TEXT,
            preferred_language TEXT DEFAULT 'english',
            created_at TEXT DEFAULT (datetime('now'))
        );
        CREATE TABLE IF NOT EXISTS mira_students (
            id TEXT PRIMARY KEY,
            user_id TEXT NOT NULL REFERENCES mira_users(id),
            name TEXT NOT NULL,
            avatar_url TEXT,
            grade TEXT DEFAULT 'Class 10',
            curriculum TEXT DEFAULT 'CBSE',
            preferred_language TEXT DEFAULT 'english',
            created_at TEXT DEFAULT (datetime('now'))
        );
        CREATE TABLE IF NOT EXISTS mira_chats (
            id TEXT PRIMARY KEY,
            title TEXT NOT NULL,
            created_by TEXT NOT NULL REFERENCES mira_users(id),
            language_setting TEXT DEFAULT 'english,hindi,tamil',
            created_at TEXT DEFAULT (datetime('now')),
            updated_at TEXT DEFAULT (datetime('now'))
        );
        CREATE TABLE IF NOT EXISTS mira_messages (
            id TEXT PRIMARY KEY,
            chat_id TEXT NOT NULL REFERENCES mira_chats(id),
            sender_type TEXT NOT NULL,
            sender_id TEXT,
            content TEXT NOT NULL,
            translated_content TEXT,
            language TEXT DEFAULT 'english',
            created_at TEXT DEFAULT (datetime('now'))
        );
        CREATE TABLE IF NOT EXISTS mira_subjects (
            id TEXT PRIMARY KEY,
            name TEXT UNIQUE NOT NULL,
            icon_name TEXT NOT NULL,
            color_hex TEXT NOT NULL,
            display_order INTEGER DEFAULT 0
        );
        CREATE TABLE IF NOT EXISTS mira_topics (
            id TEXT PRIMARY KEY,
            question TEXT NOT NULL,
            subject_id TEXT NOT NULL REFERENCES mira_subjects(id),
            grade TEXT DEFAULT 'Class 10',
            learner_count INTEGER DEFAULT 0,
            created_at TEXT DEFAULT (datetime('now'))
        );
        CREATE TABLE IF NOT EXISTS mira_chat_participants (
            id TEXT PRIMARY KEY,
            chat_id TEXT NOT NULL REFERENCES mira_chats(id),
            student_id TEXT NOT NULL REFERENCES mira_students(id),
            joined_at TEXT DEFAULT (datetime('now')),
            is_active INTEGER DEFAULT 1
        );
        CREATE TABLE IF NOT EXISTS mira_translation_history (
            id TEXT PRIMARY KEY,
            source_text TEXT NOT NULL,
            translated_text TEXT NOT NULL,
            source_lang TEXT NOT NULL,
            target_lang TEXT NOT NULL,
            user_id TEXT,
            created_at TEXT DEFAULT (datetime('now'))
        );
    """)
    seed_data(conn)
    conn.close()
    log.info(f"Database initialized at {DB_PATH}")

def seed_data(conn):
    """Seed subjects and topics if empty."""
    count = conn.execute("SELECT COUNT(*) FROM mira_subjects").fetchone()[0]
    if count > 0:
        return

    subjects = [
        ("s1", "Science", "FlaskConical", "#EF4444", 1),
        ("s2", "Math", "Grid3X3", "#6366F1", 2),
        ("s3", "English", "Type", "#14B8A6", 3),
        ("s4", "Social", "Globe", "#22C55E", 4),
        ("s5", "Hindi", "Languages", "#8B5CF6", 5),
    ]
    conn.executemany(
        "INSERT INTO mira_subjects (id, name, icon_name, color_hex, display_order) VALUES (?,?,?,?,?)",
        subjects,
    )

    topics = [
        (str(uuid.uuid4()), "Do you know why is carbon able to form a large number of compounds?", "s1", "Class 10", 10),
        (str(uuid.uuid4()), "Do you know the three factors responsible for the distribution of population in India?", "s4", "Class 10", 15),
        (str(uuid.uuid4()), "What is the difference between biodegradable and non-biodegradable waste?", "s1", "Class 10", 8),
        (str(uuid.uuid4()), "Explain the Pythagoras theorem with a proof.", "s2", "Class 10", 12),
        (str(uuid.uuid4()), "What are the main features of federalism?", "s4", "Class 10", 7),
        (str(uuid.uuid4()), "Describe the process of nutrition in Amoeba.", "s1", "Class 10", 9),
    ]
    conn.executemany(
        "INSERT INTO mira_topics (id, question, subject_id, grade, learner_count) VALUES (?,?,?,?,?)",
        topics,
    )

    # Seed a demo user
    demo_id = "demo-user-1"
    pw_hash = hashlib.sha256("demo123".encode()).hexdigest()
    conn.execute(
        "INSERT OR IGNORE INTO mira_users (id, email, name, password_hash) VALUES (?,?,?,?)",
        (demo_id, "paridhi@gmail.com", "Paridhi Mundra", pw_hash),
    )
    conn.execute(
        "INSERT OR IGNORE INTO mira_students (id, user_id, name, grade) VALUES (?,?,?,?)",
        ("student-1", demo_id, "Paridhi", "Class 10"),
    )
    conn.commit()
    log.info("Seeded demo data")


# ─── Translation via LLM (Sarvam-1) ─────────────────────────────────────────

stt_service = None
ENABLE_ML_SERVICES = os.getenv("MIRA_ENABLE_ML", "false").lower() == "true"

async def llm_translate(text: str, source_lang: str, target_lang: str) -> str:
    """Translate text using Sarvam-1 LLM (multilingual Indian language model)."""
    prompt = f"Translate the following {source_lang} text to {target_lang}. Output ONLY the translation, nothing else.\n\n{text}"
    try:
        async with httpx.AsyncClient(timeout=30.0) as client:
            resp = await client.post(
                f"{LM_STUDIO_URL}/v1/chat/completions",
                json={
                    "model": "bartowski/sarvam-1",
                    "messages": [
                        {"role": "system", "content": f"You are a translator. Translate text from {source_lang} to {target_lang}. Output only the translated text, no explanations."},
                        {"role": "user", "content": text},
                    ],
                    "temperature": 0.3,
                    "max_tokens": 512,
                    "stream": False,
                },
            )
            if resp.status_code == 200:
                data = resp.json()
                return data["choices"][0]["message"]["content"].strip()
    except Exception as e:
        log.warning(f"LLM translation failed: {e}")
    return ""

def get_stt_service():
    global stt_service
    if stt_service is None and ENABLE_ML_SERVICES:
        try:
            from backend.open_webui.services.stt import STTService
            stt_service = STTService()
            log.info("STT service loaded")
        except Exception as e:
            log.warning(f"STT service not available: {e}")
    return stt_service


# ─── Pydantic Models ────────────────────────────────────────────────────────

class LoginRequest(BaseModel):
    email: str
    password: str

class RegisterRequest(BaseModel):
    email: str
    name: str
    password: str

class CreateChatRequest(BaseModel):
    title: str
    language_setting: str = "english,hindi,tamil"

class SendMessageRequest(BaseModel):
    content: str
    original_text: str = ""  # original text in source language
    sender_type: str = "user"
    language: str = "english"
    source_language: str = ""  # detected source language code

class TranslateRequest(BaseModel):
    text: str
    source_lang: str
    target_lang: str

class CreateStudentRequest(BaseModel):
    name: str
    grade: str = "Class 10"
    curriculum: str = "CBSE"
    preferred_language: str = "english"

class TTSRequest(BaseModel):
    text: str
    language: str = "en"


# ─── App ─────────────────────────────────────────────────────────────────────

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield

app = FastAPI(title="MIRA API", version="1.0.0", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Simple token store (in production, use JWT)
active_tokens: dict[str, str] = {}  # token -> user_id

def get_current_user(token: str = Query(None, alias="token")) -> Optional[str]:
    """Simple auth - returns user_id or demo user."""
    if token and token in active_tokens:
        return active_tokens[token]
    return "demo-user-1"  # Default to demo user for now


# ─── Auth Routes (P5.2) ─────────────────────────────────────────────────────

@app.post("/api/v1/auth/login")
async def login(req: LoginRequest):
    conn = get_db()
    pw_hash = hashlib.sha256(req.password.encode()).hexdigest()
    user = conn.execute(
        "SELECT id, email, name, avatar_url, preferred_language FROM mira_users WHERE email=? AND password_hash=?",
        (req.email, pw_hash),
    ).fetchone()
    conn.close()
    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = str(uuid.uuid4())
    active_tokens[token] = user["id"]
    return {"token": token, "user": dict(user)}

@app.post("/api/v1/auth/register")
async def register(req: RegisterRequest):
    conn = get_db()
    uid = str(uuid.uuid4())
    pw_hash = hashlib.sha256(req.password.encode()).hexdigest()
    try:
        conn.execute(
            "INSERT INTO mira_users (id, email, name, password_hash) VALUES (?,?,?,?)",
            (uid, req.email, req.name, pw_hash),
        )
        conn.commit()
    except sqlite3.IntegrityError:
        conn.close()
        raise HTTPException(status_code=409, detail="Email already registered")
    conn.close()
    token = str(uuid.uuid4())
    active_tokens[token] = uid
    return {"token": token, "user": {"id": uid, "email": req.email, "name": req.name}}

@app.get("/api/v1/auth/me")
async def get_me(user_id: str = Depends(get_current_user)):
    conn = get_db()
    user = conn.execute(
        "SELECT id, email, name, avatar_url, preferred_language, created_at FROM mira_users WHERE id=?",
        (user_id,),
    ).fetchone()
    conn.close()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return dict(user)


# ─── Chat Routes (P5.3) ─────────────────────────────────────────────────────

@app.post("/api/v1/chats")
async def create_chat(req: CreateChatRequest, user_id: str = Depends(get_current_user)):
    conn = get_db()
    cid = str(uuid.uuid4())
    conn.execute(
        "INSERT INTO mira_chats (id, title, created_by, language_setting) VALUES (?,?,?,?)",
        (cid, req.title, user_id, req.language_setting),
    )
    conn.commit()
    chat = conn.execute("SELECT * FROM mira_chats WHERE id=?", (cid,)).fetchone()
    conn.close()
    return dict(chat)

@app.get("/api/v1/chats")
async def list_chats(user_id: str = Depends(get_current_user)):
    conn = get_db()
    chats = conn.execute(
        "SELECT * FROM mira_chats WHERE created_by=? ORDER BY updated_at DESC",
        (user_id,),
    ).fetchall()
    conn.close()
    return [dict(c) for c in chats]

@app.get("/api/v1/chats/{chat_id}")
async def get_chat(chat_id: str):
    conn = get_db()
    chat = conn.execute("SELECT * FROM mira_chats WHERE id=?", (chat_id,)).fetchone()
    conn.close()
    if not chat:
        raise HTTPException(status_code=404, detail="Chat not found")
    return dict(chat)

@app.post("/api/v1/chats/{chat_id}/messages")
async def send_message(chat_id: str, req: SendMessageRequest, user_id: str = Depends(get_current_user)):
    conn = get_db()
    mid = str(uuid.uuid4())
    # Store original text (in source language) as translated_content
    conn.execute(
        "INSERT INTO mira_messages (id, chat_id, sender_type, sender_id, content, translated_content, language) VALUES (?,?,?,?,?,?,?)",
        (mid, chat_id, req.sender_type, user_id, req.content, req.original_text or None, req.source_language or req.language),
    )
    conn.execute("UPDATE mira_chats SET updated_at=datetime('now') WHERE id=?", (chat_id,))
    conn.commit()

    # If user message, generate AI response via LLM
    ai_response = None
    if req.sender_type == "user":
        ai_response = await generate_ai_response(conn, chat_id, req.content)

        # Translate AI response back to user's source language via LLM
        if ai_response and req.source_language and req.source_language != "english":
            try:
                translated_ai = await llm_translate(
                    ai_response["content"], "english", req.source_language
                )
                if translated_ai:
                    ai_response["translated_content"] = translated_ai
                    ai_response["target_language"] = req.source_language
                    conn2 = get_db()
                    conn2.execute(
                        "UPDATE mira_messages SET translated_content=? WHERE id=?",
                        (translated_ai, ai_response["id"]),
                    )
                    conn2.commit()
                    conn2.close()
            except Exception as e:
                log.warning(f"Failed to translate AI response: {e}")

    msg = conn.execute("SELECT * FROM mira_messages WHERE id=?", (mid,)).fetchone()
    conn.close()

    result = {"user_message": dict(msg)}
    if ai_response:
        result["ai_response"] = ai_response
    return result

@app.get("/api/v1/chats/{chat_id}/messages")
async def get_messages(chat_id: str, limit: int = 50, offset: int = 0):
    conn = get_db()
    messages = conn.execute(
        "SELECT * FROM mira_messages WHERE chat_id=? ORDER BY created_at LIMIT ? OFFSET ?",
        (chat_id, limit, offset),
    ).fetchall()
    conn.close()
    return [dict(m) for m in messages]


# ─── LLM Integration (P5.9) ─────────────────────────────────────────────────

async def generate_ai_response(conn: sqlite3.Connection, chat_id: str, user_message: str) -> Optional[dict]:
    """Generate AI response using LM Studio (OpenAI-compatible API)."""
    try:
        # Get conversation history
        history = conn.execute(
            "SELECT sender_type, content FROM mira_messages WHERE chat_id=? ORDER BY created_at LIMIT 20",
            (chat_id,),
        ).fetchall()

        messages = [
            {"role": "system", "content": "You are MIRA, a friendly and helpful educational assistant for Indian students. You explain concepts clearly and simply. When appropriate, suggest follow-up questions."}
        ]
        for h in history:
            role = "user" if h["sender_type"] == "user" else "assistant"
            messages.append({"role": role, "content": h["content"]})
        messages.append({"role": "user", "content": user_message})

        async with httpx.AsyncClient(timeout=60.0) as client:
            resp = await client.post(
                f"{LM_STUDIO_URL}/v1/chat/completions",
                json={
                    "model": "bartowski/sarvam-1",
                    "messages": messages,
                    "temperature": 0.7,
                    "max_tokens": 1024,
                    "stream": False,
                },
            )
            if resp.status_code != 200:
                log.warning(f"LLM request failed: {resp.status_code}")
                return None

            data = resp.json()
            ai_text = data["choices"][0]["message"]["content"]

        # Save AI message
        ai_mid = str(uuid.uuid4())
        conn.execute(
            "INSERT INTO mira_messages (id, chat_id, sender_type, content, language) VALUES (?,?,?,?,?)",
            (ai_mid, chat_id, "ai", ai_text, "english"),
        )
        conn.commit()

        ai_msg = conn.execute("SELECT * FROM mira_messages WHERE id=?", (ai_mid,)).fetchone()
        return dict(ai_msg)

    except Exception as e:
        log.error(f"LLM error: {e}")
        return None


# ─── Translation Routes (P5.4 - already built, re-exposed) ──────────────────

@app.get("/api/v1/translation/languages")
async def get_languages():
    return {"languages": ["english", "hindi", "tamil", "bengali", "telugu", "marathi", "gujarati", "kannada", "malayalam", "punjabi", "odia", "assamese"]}

@app.post("/api/v1/translation/text")
async def translate_text(req: TranslateRequest):
    import time
    start = time.time()
    result = await llm_translate(req.text, req.source_lang, req.target_lang)
    elapsed = (time.time() - start) * 1000

    if not result:
        raise HTTPException(status_code=503, detail="Translation failed — LM Studio may not be running")

    return {
        "source_text": req.text,
        "source_lang": req.source_lang,
        "translated_text": result,
        "target_lang": req.target_lang,
        "timings": {"translation_ms": round(elapsed, 1)},
    }

@app.post("/api/v1/translation/voice")
async def translate_voice(
    file: UploadFile = File(...),
    target_lang: str = Form("english"),
):
    stt = get_stt_service()
    if not stt:
        raise HTTPException(status_code=503, detail="STT service not available — set MIRA_ENABLE_ML=true")

    audio_bytes = await file.read()
    stt_result = stt.transcribe(audio_bytes)

    source_lang = stt_result.get("indictrans_code", "english")
    source_lang_name = stt_result.get("language_name", "English")

    result = {
        "source_text": stt_result["text"],
        "source_lang": source_lang,
        "source_lang_name": source_lang_name,
    }

    # Translate via LLM if source language differs from target
    if source_lang != target_lang and stt_result["text"].strip():
        translated = await llm_translate(stt_result["text"], source_lang_name, target_lang)
        result["translated_text"] = translated or stt_result["text"]
        result["target_lang"] = target_lang
    else:
        result["translated_text"] = stt_result["text"]
        result["target_lang"] = source_lang

    return result


# ─── Audio Routes (P5.5) ────────────────────────────────────────────────────

@app.post("/api/v1/audio/transcriptions")
async def transcribe_audio(file: UploadFile = File(...)):
    stt = get_stt_service()
    if not stt:
        raise HTTPException(status_code=503, detail="STT service not available")

    audio_bytes = await file.read()
    result = stt.transcribe(audio_bytes)
    return result

@app.post("/api/v1/audio/speech")
async def text_to_speech(req: TTSRequest):
    # For now, return 501 - TTS (IndicF5) not yet integrated
    # Frontend falls back to browser SpeechSynthesis API
    raise HTTPException(status_code=501, detail="TTS not yet available, use browser fallback")

@app.get("/api/v1/audio/voices")
async def get_voices():
    return {"voices": [
        {"id": "default", "name": "Default", "language": "en"},
        {"id": "hindi", "name": "Hindi", "language": "hi"},
        {"id": "tamil", "name": "Tamil", "language": "ta"},
    ]}


# ─── Topics/Explore Routes (P5.6) ───────────────────────────────────────────

@app.get("/api/v1/topics")
async def list_topics(subject: Optional[str] = None, grade: str = "Class 10"):
    conn = get_db()
    if subject and subject != "All Subjects":
        topics = conn.execute(
            """SELECT t.*, s.name as subject_name, s.color_hex as subject_color
               FROM mira_topics t JOIN mira_subjects s ON t.subject_id=s.id
               WHERE s.name=? AND t.grade=? ORDER BY t.learner_count DESC""",
            (subject, grade),
        ).fetchall()
    else:
        topics = conn.execute(
            """SELECT t.*, s.name as subject_name, s.color_hex as subject_color
               FROM mira_topics t JOIN mira_subjects s ON t.subject_id=s.id
               WHERE t.grade=? ORDER BY t.learner_count DESC""",
            (grade,),
        ).fetchall()
    conn.close()
    return [dict(t) for t in topics]

@app.get("/api/v1/topics/{topic_id}")
async def get_topic(topic_id: str):
    conn = get_db()
    topic = conn.execute("SELECT * FROM mira_topics WHERE id=?", (topic_id,)).fetchone()
    conn.close()
    if not topic:
        raise HTTPException(status_code=404, detail="Topic not found")
    return dict(topic)

@app.get("/api/v1/subjects")
async def list_subjects():
    conn = get_db()
    subjects = conn.execute("SELECT * FROM mira_subjects ORDER BY display_order").fetchall()
    conn.close()
    return [dict(s) for s in subjects]

@app.get("/api/v1/grades")
async def list_grades():
    return [
        {"id": "cbse-10", "curriculum": "CBSE", "grade": "Class 10"},
        {"id": "cbse-9", "curriculum": "CBSE", "grade": "Class 9"},
        {"id": "cbse-8", "curriculum": "CBSE", "grade": "Class 8"},
    ]


# ─── Student Routes (P5.7) ──────────────────────────────────────────────────

@app.get("/api/v1/students")
async def list_students(user_id: str = Depends(get_current_user)):
    conn = get_db()
    students = conn.execute(
        "SELECT * FROM mira_students WHERE user_id=?", (user_id,)
    ).fetchall()
    conn.close()
    return [dict(s) for s in students]

@app.post("/api/v1/students")
async def create_student(req: CreateStudentRequest, user_id: str = Depends(get_current_user)):
    conn = get_db()
    sid = str(uuid.uuid4())
    conn.execute(
        "INSERT INTO mira_students (id, user_id, name, grade, curriculum, preferred_language) VALUES (?,?,?,?,?,?)",
        (sid, user_id, req.name, req.grade, req.curriculum, req.preferred_language),
    )
    conn.commit()
    student = conn.execute("SELECT * FROM mira_students WHERE id=?", (sid,)).fetchone()
    conn.close()
    return dict(student)

@app.get("/api/v1/students/{student_id}")
async def get_student(student_id: str):
    conn = get_db()
    student = conn.execute("SELECT * FROM mira_students WHERE id=?", (student_id,)).fetchone()
    conn.close()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return dict(student)


# ─── Health ──────────────────────────────────────────────────────────────────

@app.get("/api/v1/health")
async def health():
    return {
        "status": "ok",
        "services": {
            "translation": True,  # LLM-based via Sarvam-1
            "stt": get_stt_service() is not None,
            "lm_studio": LM_STUDIO_URL,
        },
    }


# ─── Main ────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8899, log_level="info")
