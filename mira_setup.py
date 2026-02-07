"""
MIRA Setup Table - Complete task database for building the MIRA app.
Creates and populates the mira_setup_table in SQLite with all tasks,
sub-tasks, and sub-sub-tasks organized by phase.

Usage:
    python mira_setup.py          # Create and populate the table
    python mira_setup.py status   # Show progress summary
    python mira_setup.py phase 1  # Show tasks for phase 1
"""

import sqlite3
import sys
from datetime import datetime

DB_PATH = "backend/data/mira_setup.db"

SCHEMA = """
CREATE TABLE IF NOT EXISTS mira_setup_table (
    id TEXT PRIMARY KEY,
    phase INTEGER NOT NULL,
    phase_name TEXT NOT NULL,
    parent_id TEXT,
    title TEXT NOT NULL,
    description TEXT,
    component_type TEXT,  -- 'layout', 'ui', 'api', 'service', 'model', 'integration'
    priority TEXT DEFAULT 'medium',  -- 'critical', 'high', 'medium', 'low'
    status TEXT DEFAULT 'pending',   -- 'pending', 'in_progress', 'completed', 'blocked'
    depends_on TEXT,  -- comma-separated task IDs
    estimated_hours REAL,
    actual_hours REAL,
    assigned_to TEXT,
    notes TEXT,
    created_at TEXT,
    updated_at TEXT,
    completed_at TEXT
);
"""

# ──────────────────────────────────────────────────────────────────────────────
# COMPLETE TASK LIST - Every component from the MIRA design screenshots
# ──────────────────────────────────────────────────────────────────────────────

TASKS = [
    # ═══════════════════════════════════════════════════════════════════════════
    # PHASE 1: Foundation & Layout
    # ═══════════════════════════════════════════════════════════════════════════
    ("P1", 1, "Foundation & Layout", None, "Phase 1: Foundation & Layout", "App shell, routing, sidebar, top nav, responsive layout", "layout", "critical"),

    # 1.1 App Shell & Routing
    ("P1.1", 1, "Foundation & Layout", "P1", "App Shell & Routing", "SvelteKit project structure and core configuration", "layout", "critical"),
    ("P1.1.1", 1, "Foundation & Layout", "P1.1", "Create SvelteKit project structure with routes", "Set up /routes for home, chat, topics, notes, library pages", "layout", "critical"),
    ("P1.1.2", 1, "Foundation & Layout", "P1.1", "Configure TailwindCSS theme matching MIRA design", "Colors: blue sidebar active, purple mic, green quiz btn, yellow notifications. Fonts: clean sans-serif", "layout", "critical"),
    ("P1.1.3", 1, "Foundation & Layout", "P1.1", "Create root layout with responsive breakpoints", "Desktop (>1024px): sidebar + content. Mobile (<768px): full-width + overlay sidebar", "layout", "critical"),
    ("P1.1.4", 1, "Foundation & Layout", "P1.1", "Set up app-level Svelte stores", "Stores: user, settings, language, currentChat, sidebarOpen, recording state", "layout", "high"),

    # 1.2 Sidebar Component
    ("P1.2", 1, "Foundation & Layout", "P1", "Sidebar Component", "Left sidebar with navigation, chat history, user profile", "ui", "critical"),
    ("P1.2.1", 1, "Foundation & Layout", "P1.2", "MIRA logo + brand header with collapse toggle", "Infinity icon logo + 'MIRA' text + sidebar collapse/expand icon button", "ui", "high"),
    ("P1.2.2", 1, "Foundation & Layout", "P1.2", "Menu items with icons and active state", "Explore (compass), Topics (lightbulb), Notes (document), Library (book). Blue bg on active item", "ui", "high"),
    ("P1.2.3", 1, "Foundation & Layout", "P1.2", "Past Chats section with + new chat button", "'Past Chats' header label + '+' icon button to create new chat", "ui", "high"),
    ("P1.2.4", 1, "Foundation & Layout", "P1.2", "Chat history list items", "Clickable list of past chat titles. Truncated text, hover highlight", "ui", "medium"),
    ("P1.2.5", 1, "Foundation & Layout", "P1.2", "User profile section at bottom", "User avatar (circular) + full name + email. Fixed to sidebar bottom", "ui", "medium"),
    ("P1.2.6", 1, "Foundation & Layout", "P1.2", "Mobile sidebar overlay with backdrop", "Slide-in overlay on mobile with semi-transparent backdrop. Tap outside to close", "ui", "high"),
    ("P1.2.7", 1, "Foundation & Layout", "P1.2", "Sidebar collapse/expand animation", "Smooth width transition. Icons-only mode when collapsed on desktop", "ui", "low"),

    # 1.3 Top Navigation Bar
    ("P1.3", 1, "Foundation & Layout", "P1", "Top Navigation Bar", "Context-aware top bar for desktop and mobile", "ui", "high"),
    ("P1.3.1", 1, "Foundation & Layout", "P1.3", "Desktop top bar: language indicator + menu dots", "Right-aligned: 'English · हिंदी · தமிழ்' text + '...' overflow menu button", "ui", "high"),
    ("P1.3.2", 1, "Foundation & Layout", "P1.3", "Mobile top bar: hamburger + plus + MIRA logo", "Left: hamburger menu icon. Center/Right: '+' new chat button + MIRA logo", "ui", "high"),
    ("P1.3.3", 1, "Foundation & Layout", "P1.3", "Language indicator component", "Displays active languages separated by '·'. Clickable to change language settings", "ui", "medium"),

    # ═══════════════════════════════════════════════════════════════════════════
    # PHASE 2: Home Page
    # ═══════════════════════════════════════════════════════════════════════════
    ("P2", 2, "Home Page", None, "Phase 2: Home Page", "Hero section, voice input, student selector, explore section, topic cards", "ui", "critical"),

    # 2.1 Hero Section
    ("P2.1", 2, "Home Page", "P2", "Hero Section", "Main heading and language display", "ui", "high"),
    ("P2.1.1", 2, "Home Page", "P2.1", "Ready to learn heading", "'Ready to learn? Ask anything!' - large centered heading text", "ui", "high"),
    ("P2.1.2", 2, "Home Page", "P2.1", "Language selector display", "'English · हिंदी · தமிழ்' below heading. Shows active translation languages", "ui", "high"),

    # 2.2 Voice Input Area
    ("P2.2", 2, "Home Page", "P2", "Voice Input Area", "Central voice recording + text input component", "ui", "critical"),
    ("P2.2.1", 2, "Home Page", "P2.2", "Large circular microphone button (idle)", "Centered purple/blue circle with mic icon. Prominent CTA for voice input", "ui", "critical"),
    ("P2.2.2", 2, "Home Page", "P2.2", "Microphone button recording state with pulse", "Active state: color change + pulsing ring animation while recording", "ui", "high"),
    ("P2.2.3", 2, "Home Page", "P2.2", "Audio waveform visualization", "Horizontal bar waveform inside input area during recording. Real-time audio levels", "ui", "high"),
    ("P2.2.4", 2, "Home Page", "P2.2", "Real-time transcription display", "Live text appearing in input field as speech is recognized", "ui", "high"),
    ("P2.2.5", 2, "Home Page", "P2.2", "Text input field with + attachment button", "Left: '+' button for attachments. Input field with placeholder. Right: send arrow", "ui", "high"),
    ("P2.2.6", 2, "Home Page", "P2.2", "Type anything placeholder", "'Type anything...' placeholder text in input field", "ui", "low"),
    ("P2.2.7", 2, "Home Page", "P2.2", "Send button (arrow icon)", "Circular arrow-up icon button to submit text/voice input", "ui", "medium"),

    # 2.3 Student Selector
    ("P2.3", 2, "Home Page", "P2", "Student Selector", "Student identity picker below input area", "ui", "high"),
    ("P2.3.1", 2, "Home Page", "P2.3", "Student label with avatar display", "'Student:' text + circular avatar of selected student", "ui", "high"),
    ("P2.3.2", 2, "Home Page", "P2.3", "Add/switch student button", "'+' button next to avatar to add or switch student profiles", "ui", "medium"),
    ("P2.3.3", 2, "Home Page", "P2.3", "Student selection dropdown/modal", "Dropdown or modal listing available student profiles to switch between", "ui", "medium"),

    # 2.4 Explore Section
    ("P2.4", 2, "Home Page", "P2", "Explore Section", "Subject browsing area with filters and topic cards", "ui", "high"),
    ("P2.4.1", 2, "Home Page", "P2.4", "Explore heading", "'Explore' section title text", "ui", "low"),
    ("P2.4.2", 2, "Home Page", "P2.4", "Class/Grade dropdown", "'CBSE | Class 10' dropdown selector for curriculum and grade", "ui", "high"),
    ("P2.4.3", 2, "Home Page", "P2.4", "Subject filter pills row", "Horizontal scrollable row of pill buttons: All Subjects, Science, Math, English, Social, Hindi", "ui", "high"),
    ("P2.4.4", 2, "Home Page", "P2.4", "Subject pill icons and color coding", "Each subject has unique icon + color: Science(red/flask), Math(blue/calc), English(teal/Aa), Social(green/globe), Hindi(purple/अ)", "ui", "medium"),
    ("P2.4.5", 2, "Home Page", "P2.4", "Mobile compact pills (icon-only)", "On mobile: pills show only colored icons without text labels. Dropdown for 'All Subjects'", "ui", "medium"),

    # 2.5 Topic Cards
    ("P2.5", 2, "Home Page", "P2", "Topic Cards", "Interactive topic question cards in explore section", "ui", "high"),
    ("P2.5.1", 2, "Home Page", "P2.5", "Topic card container with question", "Card with question text: 'Do you know why is carbon able to form...'", "ui", "high"),
    ("P2.5.2", 2, "Home Page", "P2.5", "Student avatars + learnt count", "Row of 3 small avatars + '+7 learnt this topic' text", "ui", "medium"),
    ("P2.5.3", 2, "Home Page", "P2.5", "Learn this topic button", "Gray/outline button: 'Learn this topic'", "ui", "medium"),
    ("P2.5.4", 2, "Home Page", "P2.5", "Take a quiz button", "Green button with checkmark: 'Yes, Take a quiz!'", "ui", "medium"),
    ("P2.5.5", 2, "Home Page", "P2.5", "Topic cards scrollable list", "Vertically scrollable list of topic cards. Infinite scroll or pagination", "ui", "medium"),

    # 2.6 Floating User Avatar
    ("P2.6", 2, "Home Page", "P2", "Floating User Avatar", "Current user avatar floating on right side", "ui", "low"),
    ("P2.6.1", 2, "Home Page", "P2.6", "Floating circular avatar (desktop)", "Purple circle with user initial 'P', fixed position on right side of viewport", "ui", "low"),

    # ═══════════════════════════════════════════════════════════════════════════
    # PHASE 3: Chat/Conversation View
    # ═══════════════════════════════════════════════════════════════════════════
    ("P3", 3, "Chat/Conversation View", None, "Phase 3: Chat/Conversation View", "Full chat interface with messages, AI responses, multi-student support", "ui", "critical"),

    # 3.1 Chat Container
    ("P3.1", 3, "Chat/Conversation View", "P3", "Chat Container", "Main chat view layout", "ui", "critical"),
    ("P3.1.1", 3, "Chat/Conversation View", "P3.1", "Chat view layout with scrollable messages", "Full-height scrollable message area between top bar and input bar", "ui", "critical"),
    ("P3.1.2", 3, "Chat/Conversation View", "P3.1", "Auto-scroll to latest message", "Automatically scroll to bottom when new messages arrive. Manual scroll detection", "ui", "high"),
    ("P3.1.3", 3, "Chat/Conversation View", "P3.1", "Top bar with language indicator + menu", "Chat-specific top bar: language pills + '...' overflow menu", "ui", "high"),

    # 3.2 User Message Bubble
    ("P3.2", 3, "Chat/Conversation View", "P3", "User Message Bubble", "User-sent message component", "ui", "high"),
    ("P3.2.1", 3, "Chat/Conversation View", "P3.2", "Right-aligned message bubble", "Blue/gray rounded bubble, right-aligned. Contains user's text", "ui", "high"),
    ("P3.2.2", 3, "Chat/Conversation View", "P3.2", "Student label with avatar below message", "'Student:' + avatar displayed below the message bubble", "ui", "medium"),

    # 3.3 AI Response Component
    ("P3.3", 3, "Chat/Conversation View", "P3", "AI Response Component", "MIRA AI response with rich content", "ui", "critical"),
    ("P3.3.1", 3, "Chat/Conversation View", "P3.3", "MIRA icon + TTS playback button", "Left: MIRA infinity icon. Next to it: speaker icon for text-to-speech playback", "ui", "high"),
    ("P3.3.2", 3, "Chat/Conversation View", "P3.3", "Structured text with markdown rendering", "Render AI response with proper formatting: paragraphs, bold, etc.", "ui", "high"),
    ("P3.3.3", 3, "Chat/Conversation View", "P3.3", "Bullet point list rendering", "Properly styled bullet lists for structured explanations", "ui", "medium"),
    ("P3.3.4", 3, "Chat/Conversation View", "P3.3", "Follow-up suggestion links", "Clickable suggestion links with arrow icon: 'Tell me about X ↗'. Auto-fill input on click", "ui", "high"),
    ("P3.3.5", 3, "Chat/Conversation View", "P3.3", "Action bar: copy, like, dislike, share", "Icon buttons below response: copy, thumbs-up, thumbs-down, share/regenerate", "ui", "medium"),

    # 3.4 TTS Playback
    ("P3.4", 3, "Chat/Conversation View", "P3", "TTS Playback", "Text-to-speech audio playback for AI responses", "integration", "high"),
    ("P3.4.1", 3, "Chat/Conversation View", "P3.4", "Speaker icon button on AI messages", "Clickable speaker icon triggers TTS of the response text", "ui", "high"),
    ("P3.4.2", 3, "Chat/Conversation View", "P3.4", "Audio playback state management", "Playing/paused/stopped states. Visual indicator when audio is playing", "ui", "medium"),
    ("P3.4.3", 3, "Chat/Conversation View", "P3.4", "TTS API integration", "Call /api/v1/audio/speech with response text, play returned audio", "integration", "high"),

    # 3.5 Student Join Notifications
    ("P3.5", 3, "Chat/Conversation View", "P3", "Student Join Notifications", "Real-time notifications when students join the chat room", "ui", "medium"),
    ("P3.5.1", 3, "Chat/Conversation View", "P3.5", "Yellow pill notification component", "Centered yellow/amber pill: 'Student Koala joined the chat!'", "ui", "medium"),
    ("P3.5.2", 3, "Chat/Conversation View", "P3.5", "Notification animation", "Fade-in animation when notification appears in chat stream", "ui", "low"),

    # 3.6 Multi-Student Bar
    ("P3.6", 3, "Chat/Conversation View", "P3", "Multi-Student Avatar Bar", "Shows all students currently in the chat room", "ui", "medium"),
    ("P3.6.1", 3, "Chat/Conversation View", "P3.6", "Student label with stacked avatars", "'Student:' + overlapping circular avatars of all participants", "ui", "medium"),
    ("P3.6.2", 3, "Chat/Conversation View", "P3.6", "Active student highlight", "Current user's avatar has a colored ring/border to distinguish", "ui", "low"),

    # 3.7 Bottom Input Bar (Chat)
    ("P3.7", 3, "Chat/Conversation View", "P3", "Bottom Input Bar (Chat)", "Message input area at bottom of chat view", "ui", "critical"),
    ("P3.7.1", 3, "Chat/Conversation View", "P3.7", "Microphone button (blue circle)", "Left: blue circular mic button for voice input in chat", "ui", "high"),
    ("P3.7.2", 3, "Chat/Conversation View", "P3.7", "Attachment + button", "'+' button for file/image attachments", "ui", "medium"),
    ("P3.7.3", 3, "Chat/Conversation View", "P3.7", "Text input field in chat", "Input field with current text or placeholder", "ui", "high"),
    ("P3.7.4", 3, "Chat/Conversation View", "P3.7", "Send button in chat", "Arrow-up send button, enabled when input has content", "ui", "high"),
    ("P3.7.5", 3, "Chat/Conversation View", "P3.7", "Voice recording mode with waveform in chat", "When recording: input area shows waveform + live transcription", "ui", "high"),

    # ═══════════════════════════════════════════════════════════════════════════
    # PHASE 4: Voice & Translation Pipeline (Frontend)
    # ═══════════════════════════════════════════════════════════════════════════
    ("P4", 4, "Voice & Translation Pipeline", None, "Phase 4: Voice & Translation Pipeline", "Frontend voice recording, STT, translation, TTS integration", "integration", "critical"),

    # 4.1 Voice Recording
    ("P4.1", 4, "Voice & Translation Pipeline", "P4", "Voice Recording", "Browser audio capture and processing", "integration", "critical"),
    ("P4.1.1", 4, "Voice & Translation Pipeline", "P4.1", "MediaRecorder API integration", "Capture audio from microphone using MediaRecorder. Handle permissions", "integration", "critical"),
    ("P4.1.2", 4, "Voice & Translation Pipeline", "P4.1", "Audio stream with echo/noise cancellation", "getUserMedia with echoCancellation, noiseSuppression, autoGainControl", "integration", "high"),
    ("P4.1.3", 4, "Voice & Translation Pipeline", "P4.1", "Real-time RMS level for waveform", "AnalyserNode to compute audio levels for visualization", "integration", "medium"),
    ("P4.1.4", 4, "Voice & Translation Pipeline", "P4.1", "Waveform visualization component", "Animated bar-style waveform synced to audio levels", "ui", "medium"),
    ("P4.1.5", 4, "Voice & Translation Pipeline", "P4.1", "Recording start/stop/cancel controls", "State machine: idle → recording → processing → done/cancelled", "integration", "high"),

    # 4.2 Speech-to-Text
    ("P4.2", 4, "Voice & Translation Pipeline", "P4", "Speech-to-Text Integration", "STT API client and UI", "integration", "critical"),
    ("P4.2.1", 4, "Voice & Translation Pipeline", "P4.2", "STT API client", "POST audio blob to /api/v1/audio/transcriptions, receive text + detected language", "integration", "critical"),
    ("P4.2.2", 4, "Voice & Translation Pipeline", "P4.2", "Real-time transcription display", "Show transcribed text in input field as it arrives", "ui", "high"),
    ("P4.2.3", 4, "Voice & Translation Pipeline", "P4.2", "Language auto-detection display", "Show detected language badge/indicator after transcription", "ui", "medium"),

    # 4.3 Translation
    ("P4.3", 4, "Voice & Translation Pipeline", "P4", "Translation Integration", "Translation API client and UI", "integration", "critical"),
    ("P4.3.1", 4, "Voice & Translation Pipeline", "P4.3", "Translation API client", "POST text to /api/v1/translation/text or /voice, receive translated text", "integration", "critical"),
    ("P4.3.2", 4, "Voice & Translation Pipeline", "P4.3", "Language pair selection UI", "Dropdown/selector for source and target language in settings or chat", "ui", "high"),
    ("P4.3.3", 4, "Voice & Translation Pipeline", "P4.3", "Translation result display", "Show original + translated text side by side or inline", "ui", "medium"),

    # 4.4 Text-to-Speech
    ("P4.4", 4, "Voice & Translation Pipeline", "P4", "Text-to-Speech Integration", "TTS playback for translated/AI text", "integration", "high"),
    ("P4.4.1", 4, "Voice & Translation Pipeline", "P4.4", "TTS API client", "POST text to /api/v1/audio/speech, receive audio blob, play it", "integration", "high"),
    ("P4.4.2", 4, "Voice & Translation Pipeline", "P4.4", "Audio playback manager", "Play/pause/stop audio. Queue multiple audio segments", "integration", "medium"),
    ("P4.4.3", 4, "Voice & Translation Pipeline", "P4.4", "Language-specific voice selection", "Select appropriate TTS voice based on target language", "integration", "medium"),

    # ═══════════════════════════════════════════════════════════════════════════
    # PHASE 5: API Gateway & Backend
    # ═══════════════════════════════════════════════════════════════════════════
    ("P5", 5, "API Gateway & Backend", None, "Phase 5: API Gateway & Backend", "Unified API, all routes, handlers, middleware", "api", "critical"),

    # 5.1 Unified API Gateway
    ("P5.1", 5, "API Gateway & Backend", "P5", "Unified API Gateway", "FastAPI app core setup", "api", "critical"),
    ("P5.1.1", 5, "API Gateway & Backend", "P5.1", "FastAPI app with CORS middleware", "Create FastAPI app, configure CORS for frontend origin", "api", "critical"),
    ("P5.1.2", 5, "API Gateway & Backend", "P5.1", "API versioning /api/v1/", "All routes under /api/v1/ prefix. Version management", "api", "high"),
    ("P5.1.3", 5, "API Gateway & Backend", "P5.1", "Request/response logging middleware", "Log all API requests with timing, status codes", "api", "medium"),
    ("P5.1.4", 5, "API Gateway & Backend", "P5.1", "Error handling middleware", "Global exception handler returning consistent JSON error responses", "api", "high"),

    # 5.2 Auth Routes
    ("P5.2", 5, "API Gateway & Backend", "P5", "Auth Routes", "Authentication and user session management", "api", "high"),
    ("P5.2.1", 5, "API Gateway & Backend", "P5.2", "POST /auth/login", "Email/password login, return JWT token", "api", "high"),
    ("P5.2.2", 5, "API Gateway & Backend", "P5.2", "POST /auth/register", "New user registration with validation", "api", "high"),
    ("P5.2.3", 5, "API Gateway & Backend", "P5.2", "GET /auth/me", "Return current authenticated user profile", "api", "high"),
    ("P5.2.4", 5, "API Gateway & Backend", "P5.2", "JWT token management", "Token creation, validation, refresh, middleware dependency", "api", "high"),

    # 5.3 Chat Routes
    ("P5.3", 5, "API Gateway & Backend", "P5", "Chat Routes", "Chat CRUD and message management", "api", "critical"),
    ("P5.3.1", 5, "API Gateway & Backend", "P5.3", "POST /chats - create chat", "Create new chat session, return chat ID", "api", "critical"),
    ("P5.3.2", 5, "API Gateway & Backend", "P5.3", "GET /chats - list chats", "List user's chat history with pagination", "api", "high"),
    ("P5.3.3", 5, "API Gateway & Backend", "P5.3", "GET /chats/:id - get chat", "Get single chat with metadata", "api", "high"),
    ("P5.3.4", 5, "API Gateway & Backend", "P5.3", "POST /chats/:id/messages - send message", "Send message to chat, trigger LLM response", "api", "critical"),
    ("P5.3.5", 5, "API Gateway & Backend", "P5.3", "GET /chats/:id/messages - get messages", "Get all messages in a chat with pagination", "api", "high"),

    # 5.4 Translation Routes (already built)
    ("P5.4", 5, "API Gateway & Backend", "P5", "Translation Routes", "IndicTrans2 translation endpoints", "api", "critical"),
    ("P5.4.1", 5, "API Gateway & Backend", "P5.4", "GET /translation/languages", "Return list of supported languages", "api", "high"),
    ("P5.4.2", 5, "API Gateway & Backend", "P5.4", "POST /translation/text", "Translate text between language pairs", "api", "critical"),
    ("P5.4.3", 5, "API Gateway & Backend", "P5.4", "POST /translation/voice", "Audio → STT → Translation pipeline", "api", "critical"),
    ("P5.4.4", 5, "API Gateway & Backend", "P5.4", "POST /translation/preload", "Pre-load all translation models", "api", "medium"),

    # 5.5 Audio Routes
    ("P5.5", 5, "API Gateway & Backend", "P5", "Audio Routes", "STT and TTS endpoints", "api", "critical"),
    ("P5.5.1", 5, "API Gateway & Backend", "P5.5", "POST /audio/transcriptions", "Whisper STT: audio file → text + detected language", "api", "critical"),
    ("P5.5.2", 5, "API Gateway & Backend", "P5.5", "POST /audio/speech", "TTS: text → audio file (IndicF5 or Kokoro)", "api", "critical"),
    ("P5.5.3", 5, "API Gateway & Backend", "P5.5", "GET /audio/voices", "List available TTS voices per language", "api", "medium"),

    # 5.6 Topics/Explore Routes
    ("P5.6", 5, "API Gateway & Backend", "P5", "Topics/Explore Routes", "Educational content browsing", "api", "high"),
    ("P5.6.1", 5, "API Gateway & Backend", "P5.6", "GET /topics - list topics", "List topics with filters (subject, grade). Pagination", "api", "high"),
    ("P5.6.2", 5, "API Gateway & Backend", "P5.6", "GET /topics/:id - get topic", "Get single topic with question, learner count, etc.", "api", "medium"),
    ("P5.6.3", 5, "API Gateway & Backend", "P5.6", "GET /subjects - list subjects", "Return subjects: Science, Math, English, Social, Hindi", "api", "medium"),
    ("P5.6.4", 5, "API Gateway & Backend", "P5.6", "GET /grades - list grades", "Return available grades/classes: CBSE Class 10, etc.", "api", "medium"),

    # 5.7 Student/User Routes
    ("P5.7", 5, "API Gateway & Backend", "P5", "Student/User Routes", "Student profile management", "api", "high"),
    ("P5.7.1", 5, "API Gateway & Backend", "P5.7", "GET /students - list students", "List student profiles for current user", "api", "high"),
    ("P5.7.2", 5, "API Gateway & Backend", "P5.7", "POST /students - create student", "Create new student profile (name, avatar, grade)", "api", "high"),
    ("P5.7.3", 5, "API Gateway & Backend", "P5.7", "GET /students/:id - get student", "Get single student profile details", "api", "medium"),

    # 5.8 WebSocket (Real-time)
    ("P5.8", 5, "API Gateway & Backend", "P5", "WebSocket Real-time", "Socket.IO for live chat features", "api", "high"),
    ("P5.8.1", 5, "API Gateway & Backend", "P5.8", "Socket.IO server setup", "Configure Socket.IO with CORS, auth middleware", "api", "high"),
    ("P5.8.2", 5, "API Gateway & Backend", "P5.8", "Chat room join/leave events", "Handle student joining/leaving chat rooms", "api", "high"),
    ("P5.8.3", 5, "API Gateway & Backend", "P5.8", "Real-time message broadcast", "Broadcast new messages to all room participants", "api", "high"),
    ("P5.8.4", 5, "API Gateway & Backend", "P5.8", "Student join notification events", "Emit 'Student X joined the chat!' to room", "api", "medium"),
    ("P5.8.5", 5, "API Gateway & Backend", "P5.8", "Typing indicator events", "Show when another student is typing", "api", "low"),

    # 5.9 LLM Integration
    ("P5.9", 5, "API Gateway & Backend", "P5", "LLM Integration", "LM Studio / Ollama model integration", "integration", "critical"),
    ("P5.9.1", 5, "API Gateway & Backend", "P5.9", "LM Studio API client (OpenAI-compatible)", "HTTP client for localhost:1234/v1/chat/completions", "integration", "critical"),
    ("P5.9.2", 5, "API Gateway & Backend", "P5.9", "Chat completion with Sarvam-1/Gemma-2", "Send conversation history, get AI response. Model selection logic", "integration", "critical"),
    ("P5.9.3", 5, "API Gateway & Backend", "P5.9", "Streaming response handler", "SSE streaming for real-time token-by-token response display", "integration", "high"),
    ("P5.9.4", 5, "API Gateway & Backend", "P5.9", "Context management", "Maintain conversation history, system prompts, token limits", "integration", "high"),

    # ═══════════════════════════════════════════════════════════════════════════
    # PHASE 6: Database Models
    # ═══════════════════════════════════════════════════════════════════════════
    ("P6", 6, "Database Models", None, "Phase 6: Database Models", "SQLAlchemy/SQLite models for all entities", "model", "critical"),
    ("P6.1", 6, "Database Models", "P6", "User model", "id, email, name, password_hash, avatar_url, created_at", "model", "critical"),
    ("P6.2", 6, "Database Models", "P6", "Student model", "id, user_id (FK), name, avatar_url, grade, curriculum, preferred_language", "model", "critical"),
    ("P6.3", 6, "Database Models", "P6", "Chat model", "id, title, created_by (FK), created_at, updated_at, language_setting", "model", "critical"),
    ("P6.4", 6, "Database Models", "P6", "Message model", "id, chat_id (FK), sender_type (user/ai), sender_id, content, translated_content, language, created_at", "model", "critical"),
    ("P6.5", 6, "Database Models", "P6", "Topic model", "id, question, subject_id (FK), grade, learner_count, created_at", "model", "high"),
    ("P6.6", 6, "Database Models", "P6", "Subject model", "id, name, icon, color, display_order", "model", "high"),
    ("P6.7", 6, "Database Models", "P6", "TranslationHistory model", "id, source_text, translated_text, source_lang, target_lang, user_id, created_at", "model", "medium"),
    ("P6.8", 6, "Database Models", "P6", "ChatParticipant model", "id, chat_id (FK), student_id (FK), joined_at, is_active", "model", "high"),

    # ═══════════════════════════════════════════════════════════════════════════
    # PHASE 7: Mobile Responsive
    # ═══════════════════════════════════════════════════════════════════════════
    ("P7", 7, "Mobile Responsive", None, "Phase 7: Mobile Responsive", "Mobile-specific layouts and interactions", "ui", "high"),
    ("P7.1", 7, "Mobile Responsive", "P7", "Mobile sidebar overlay with slide animation", "Left-slide overlay sidebar with backdrop. Swipe to close", "ui", "high"),
    ("P7.2", 7, "Mobile Responsive", "P7", "Mobile home layout (stacked full-width)", "All home components stacked vertically, full viewport width", "ui", "high"),
    ("P7.3", 7, "Mobile Responsive", "P7", "Mobile chat layout", "Full-screen chat with bottom input bar. No sidebar visible", "ui", "high"),
    ("P7.4", 7, "Mobile Responsive", "P7", "Compact subject pills (icon-only)", "Subject pills show only colored icon circles on mobile", "ui", "medium"),
    ("P7.5", 7, "Mobile Responsive", "P7", "Touch-friendly voice recording", "Larger tap targets for mic button. Hold-to-record option", "ui", "medium"),
    ("P7.6", 7, "Mobile Responsive", "P7", "PWA configuration", "manifest.json, service worker for offline-capable mobile experience", "ui", "medium"),
]


def create_db():
    """Create the database and populate with all tasks."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("DROP TABLE IF EXISTS mira_setup_table")
    cursor.execute(SCHEMA)

    now = datetime.now().isoformat()

    for task in TASKS:
        task_id, phase, phase_name, parent_id, title, description, comp_type, priority = task

        # Mark already-completed translation tasks
        status = "pending"
        if task_id in ("P5.4", "P5.4.1", "P5.4.2", "P5.4.3", "P5.4.4"):
            status = "completed"

        cursor.execute("""
            INSERT INTO mira_setup_table
            (id, phase, phase_name, parent_id, title, description, component_type, priority, status, created_at, updated_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (task_id, phase, phase_name, parent_id, title, description, comp_type, priority, status, now, now))

    conn.commit()

    # Print summary
    cursor.execute("SELECT COUNT(*) FROM mira_setup_table")
    total = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM mira_setup_table WHERE parent_id IS NULL")
    phases = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM mira_setup_table WHERE status = 'completed'")
    completed = cursor.fetchone()[0]

    print(f"\n{'='*60}")
    print(f"  MIRA Setup Table Created Successfully")
    print(f"{'='*60}")
    print(f"  Total tasks:     {total}")
    print(f"  Phases:          {phases}")
    print(f"  Completed:       {completed}")
    print(f"  Remaining:       {total - completed}")
    print(f"  Database:        {DB_PATH}")
    print(f"{'='*60}\n")

    show_phase_summary(cursor)
    conn.close()


def show_phase_summary(cursor):
    """Show task count per phase."""
    cursor.execute("""
        SELECT phase, phase_name,
               COUNT(*) as total,
               SUM(CASE WHEN status = 'completed' THEN 1 ELSE 0 END) as done,
               SUM(CASE WHEN status = 'in_progress' THEN 1 ELSE 0 END) as wip
        FROM mira_setup_table
        WHERE parent_id IS NOT NULL
        GROUP BY phase
        ORDER BY phase
    """)
    rows = cursor.fetchall()

    print(f"  {'Phase':<35} {'Total':>6} {'Done':>6} {'WIP':>6} {'Left':>6}")
    print(f"  {'-'*35} {'-'*6} {'-'*6} {'-'*6} {'-'*6}")
    for row in rows:
        phase, name, total, done, wip = row
        left = total - done - wip
        marker = "✅" if left == 0 else "🔨" if wip > 0 else "⬜"
        print(f"  {marker} P{phase}: {name:<28} {total:>6} {done:>6} {wip:>6} {left:>6}")

    cursor.execute("SELECT COUNT(*) FROM mira_setup_table WHERE parent_id IS NOT NULL")
    grand_total = cursor.fetchone()[0]
    cursor.execute("SELECT COUNT(*) FROM mira_setup_table WHERE parent_id IS NOT NULL AND status = 'completed'")
    grand_done = cursor.fetchone()[0]
    pct = (grand_done / grand_total * 100) if grand_total > 0 else 0
    print(f"\n  Overall Progress: {grand_done}/{grand_total} ({pct:.1f}%)\n")


def show_status():
    """Show current progress."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    show_phase_summary(cursor)
    conn.close()


def show_phase(phase_num):
    """Show all tasks for a specific phase."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        SELECT id, title, priority, status, component_type
        FROM mira_setup_table
        WHERE phase = ? AND parent_id IS NOT NULL
        ORDER BY id
    """, (phase_num,))
    rows = cursor.fetchall()

    if not rows:
        print(f"No tasks found for phase {phase_num}")
        return

    print(f"\n  Phase {phase_num} Tasks:")
    print(f"  {'ID':<10} {'Status':<12} {'Priority':<10} {'Type':<12} {'Title'}")
    print(f"  {'-'*10} {'-'*12} {'-'*10} {'-'*12} {'-'*40}")
    for row in rows:
        tid, title, pri, status, ctype = row
        icon = {"completed": "✅", "in_progress": "🔨", "pending": "⬜", "blocked": "🚫"}.get(status, "?")
        print(f"  {tid:<10} {icon} {status:<10} {pri:<10} {ctype:<12} {title}")
    conn.close()


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "status":
        show_status()
    elif len(sys.argv) > 2 and sys.argv[1] == "phase":
        show_phase(int(sys.argv[2]))
    else:
        create_db()
