"""
MIRA Setup Table V2 - Updated for Next.js + shadcn/ui stack.
Every task maps to exact shadcn components and styling from the design spec.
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
    component_type TEXT,
    shadcn_components TEXT,
    styling_notes TEXT,
    priority TEXT DEFAULT 'medium',
    status TEXT DEFAULT 'pending',
    depends_on TEXT,
    estimated_hours REAL,
    created_at TEXT,
    updated_at TEXT,
    completed_at TEXT
);
"""

TASKS = [
    # ═══════════════════════════════════════════════════════════════════════════
    # PHASE 0: Project Scaffolding (Next.js + shadcn)
    # ═══════════════════════════════════════════════════════════════════════════

    # (id, phase, phase_name, parent_id, title, description, comp_type, shadcn, styling, priority, status, depends, hours)

    ("P0", 0, "Project Scaffolding", None,
     "Phase 0: Project Scaffolding",
     "Next.js 14 App Router + shadcn/ui + Tailwind setup",
     "setup", None, None, "critical", "pending", None, 1),

    ("P0.1", 0, "Project Scaffolding", "P0",
     "Create Next.js 14 project with App Router",
     "npx create-next-app@latest mira-frontend --typescript --tailwind --eslint --app --src-dir",
     "setup", None, None, "critical", "pending", None, 0.5),

    ("P0.2", 0, "Project Scaffolding", "P0",
     "Initialize shadcn/ui",
     "npx shadcn@latest init. Configure with New York style, Slate base color, CSS variables",
     "setup", None, None, "critical", "pending", "P0.1", 0.25),

    ("P0.3", 0, "Project Scaffolding", "P0",
     "Install all required shadcn components",
     "Avatar, Badge, Button, Card, DropdownMenu, Input, ScrollArea, Select, Separator, Sheet, Sidebar, Toggle, ToggleGroup, Tooltip",
     "setup", "Avatar,Badge,Button,Card,DropdownMenu,Input,ScrollArea,Select,Separator,Sheet,Sidebar,Toggle,ToggleGroup,Tooltip",
     None, "critical", "pending", "P0.2", 0.25),

    ("P0.4", 0, "Project Scaffolding", "P0",
     "Install Lucide React icons",
     "npm install lucide-react. Icons needed: Mic, Compass, Lightbulb, FileText, BookOpen, Plus, ArrowUp, ArrowUpRight, Menu, MoreHorizontal, Copy, ThumbsUp, ThumbsDown, RefreshCw, Volume2, Check, ChevronDown, X",
     "setup", None, None, "critical", "pending", "P0.1", 0.1),

    ("P0.5", 0, "Project Scaffolding", "P0",
     "Configure Tailwind theme with MIRA color palette",
     "Add custom colors: navy-900 #1E293B, indigo-900 #312E81, subject colors (red-500, indigo-500, teal-500, green-500, violet-500), amber notification colors. Font: Inter",
     "setup", None,
     "navy-900:#1E293B, indigo-900:#312E81, indigo-50:#EEF2FF, indigo-700:#4338CA, red-500:#EF4444, indigo-500:#6366F1, teal-500:#14B8A6, green-500:#22C55E, violet-500:#8B5CF6, amber-100:#FEF3C7, amber-800:#92400E",
     "critical", "pending", "P0.2", 0.25),

    ("P0.6", 0, "Project Scaffolding", "P0",
     "Install socket.io-client for real-time",
     "npm install socket.io-client",
     "setup", None, None, "high", "pending", "P0.1", 0.1),

    ("P0.7", 0, "Project Scaffolding", "P0",
     "Create app directory structure",
     "src/app/(home), src/app/chat/[id], src/components/sidebar, src/components/home, src/components/chat, src/components/shared, src/lib/api, src/lib/stores, src/lib/hooks",
     "setup", None, None, "critical", "pending", "P0.1", 0.25),

    # ═══════════════════════════════════════════════════════════════════════════
    # PHASE 1: Global & Sidebar Components
    # ═══════════════════════════════════════════════════════════════════════════

    ("P1", 1, "Global & Sidebar", None,
     "Phase 1: Global & Sidebar Components",
     "Shared components: logo, sidebar, top bars, avatars, layout",
     "ui", None, None, "critical", "pending", "P0", 6),

    # Global components
    ("P1.1", 1, "Global & Sidebar", "P1",
     "MiraLogo component",
     "Dark navy circle (32px) with white infinity ∞ icon + optional 'MIRA' text label. Props: showText, size",
     "ui", "Custom",
     "Circle: bg-slate-800 rounded-full. Icon: white ∞ svg 18px. Text: font-bold text-slate-800 text-base",
     "high", "pending", None, 0.5),

    ("P1.2", 1, "Global & Sidebar", "P1",
     "LanguageIndicator component",
     "Displays 'English · हिंदी · தமிழ்'. Props: languages[], onClick. Clickable to open language settings",
     "ui", "Custom",
     "text-sm text-gray-500. Separator: ' · ' (middle dot U+00B7). Hover: text-gray-700 cursor-pointer",
     "medium", "pending", None, 0.25),

    ("P1.3", 1, "Global & Sidebar", "P1",
     "FloatingUserAvatar component",
     "Fixed position purple circle with user initial on right edge. Desktop only. Props: user, className",
     "ui", "Avatar,AvatarFallback",
     "fixed right-6 top-1/3 z-50. w-10 h-10 bg-violet-500 text-white font-semibold. Hidden on mobile (hidden md:flex)",
     "low", "pending", None, 0.25),

    ("P1.4", 1, "Global & Sidebar", "P1",
     "AvatarStack component",
     "Overlapping circular avatars with optional +N count. Props: users[], max, size, showCount",
     "ui", "Avatar,AvatarImage,AvatarFallback",
     "flex -space-x-2. Each avatar: ring-2 ring-white. Count text: text-xs text-gray-500 ml-2",
     "medium", "pending", None, 0.5),

    # Sidebar
    ("P1.5", 1, "Global & Sidebar", "P1",
     "AppSidebar container",
     "Desktop: fixed left 220px, white bg, border-r. Mobile: Sheet side=left 260px with overlay backdrop",
     "ui", "Sheet,SheetContent,SheetTrigger",
     "Desktop: w-[220px] border-r border-gray-200 bg-white h-screen fixed left-0 top-0. Mobile: Sheet with SheetContent side=left w-[260px]",
     "critical", "pending", None, 1),

    ("P1.6", 1, "Global & Sidebar", "P1",
     "SidebarHeader component",
     "Flex row: MiraLogo(showText=true) left + collapse toggle icon button right. Height 56px",
     "ui", "Button",
     "flex items-center justify-between h-14 px-4. Toggle: Button variant=ghost size=icon",
     "high", "pending", "P1.1", 0.25),

    ("P1.7", 1, "Global & Sidebar", "P1",
     "SidebarNavItem component",
     "Icon + label, active state with blue bg. Props: icon, label, href, isActive",
     "ui", "Button",
     "h-10 px-3 rounded-lg flex items-center gap-3 text-sm font-medium. Active: bg-indigo-50 text-indigo-700. Inactive: text-gray-600 hover:bg-gray-100. Icons: 18px",
     "high", "pending", None, 0.5),

    ("P1.8", 1, "Global & Sidebar", "P1",
     "SidebarNav section (Explore, Topics, Notes, Library)",
     "Menu Item label + 4 SidebarNavItem components. Icons: Compass, Lightbulb, FileText, BookOpen",
     "ui", "Custom",
     "Label: text-[11px] text-gray-500 uppercase tracking-wider px-4 mb-2. List: flex flex-col gap-1 px-2",
     "high", "pending", "P1.7", 0.25),

    ("P1.9", 1, "Global & Sidebar", "P1",
     "SidebarChatHistory section",
     "'Past Chats' header + '+' button + list of SidebarChatItem. Props: chats[], onNewChat, onSelectChat",
     "ui", "Button,ScrollArea",
     "Header: flex justify-between items-center px-4. Label: text-xs text-gray-500 font-medium. Plus: Button variant=ghost size=icon. List: ScrollArea flex-1",
     "high", "pending", None, 0.5),

    ("P1.10", 1, "Global & Sidebar", "P1",
     "SidebarChatItem component",
     "Clickable chat title, truncated. Props: title, id, isActive, onClick",
     "ui", "Button",
     "text-sm text-gray-700 px-4 py-2 rounded-md hover:bg-gray-100 truncate w-full text-left cursor-pointer",
     "medium", "pending", None, 0.25),

    ("P1.11", 1, "Global & Sidebar", "P1",
     "SidebarUserProfile component",
     "Avatar + name + email, fixed to sidebar bottom. Props: user",
     "ui", "Avatar,AvatarImage,Separator",
     "flex items-center gap-3 px-4 py-3 border-t border-gray-100. Name: text-sm font-semibold. Email: text-xs text-gray-500",
     "medium", "pending", None, 0.25),

    # Top bars
    ("P1.12", 1, "Global & Sidebar", "P1",
     "DesktopTopBar component (chat view)",
     "Sticky top bar: language indicator right + MoreHorizontal menu. Only in chat view",
     "ui", "Button",
     "sticky top-0 z-40 bg-white border-b border-gray-200 h-14 flex items-center justify-end px-6 gap-4",
     "high", "pending", "P1.2", 0.25),

    ("P1.13", 1, "Global & Sidebar", "P1",
     "MobileTopBar component",
     "Hamburger left + Plus center + MiraLogo right. Triggers Sheet sidebar on hamburger click",
     "ui", "Button,SheetTrigger",
     "sticky top-0 z-40 bg-white h-12 flex items-center justify-between px-3 md:hidden",
     "high", "pending", "P1.1", 0.25),

    ("P1.14", 1, "Global & Sidebar", "P1",
     "RootLayout with sidebar + content area",
     "Desktop: sidebar fixed left + main content with left margin. Mobile: full-width + Sheet sidebar. Responsive breakpoint at md (768px)",
     "ui", "Sheet",
     "Desktop: ml-[220px]. Mobile: ml-0. Transition smooth. Main: flex-1 min-h-screen",
     "critical", "pending", "P1.5,P1.13", 0.5),

    # ═══════════════════════════════════════════════════════════════════════════
    # PHASE 2: Home Page Components
    # ═══════════════════════════════════════════════════════════════════════════

    ("P2", 2, "Home Page", None,
     "Phase 2: Home Page Components",
     "Hero, voice input, student selector, explore section, topic cards",
     "ui", None, None, "critical", "pending", "P1", 8),

    ("P2.1", 2, "Home Page", "P2",
     "HeroSection component",
     "Centered heading 'Ready to learn? Ask anything!' + LanguageIndicator below",
     "ui", "Custom",
     "text-center. Heading: text-[28px] font-semibold text-gray-900. Subtitle: mt-2. Container: max-w-2xl mx-auto pt-8",
     "high", "pending", None, 0.25),

    ("P2.2", 2, "Home Page", "P2",
     "MicButton component",
     "Large circular mic button. Props: isRecording, onClick, size(lg/md). Two states: idle (solid navy) and recording (pulse animation)",
     "ui", "Button",
     "rounded-full shadow-lg. Large: w-14 h-14. Medium: w-11 h-11. Idle: bg-[#312E81] hover:bg-[#3730A3]. Recording: animate-pulse ring-4 ring-indigo-300. Icon: text-white w-6 h-6",
     "critical", "pending", None, 0.5),

    ("P2.3", 2, "Home Page", "P2",
     "AudioWaveform component",
     "Bar-style waveform visualization. Props: levels[], isActive. 40-50 vertical bars with varying heights",
     "ui", "Custom",
     "flex items-center justify-center gap-[3px] h-12. Each bar: w-[2.5px] rounded-full bg-gray-500 transition-all duration-75. Heights: 4px to 40px based on audio level",
     "high", "pending", None, 1),

    ("P2.4", 2, "Home Page", "P2",
     "VoiceInputArea component (home variant)",
     "Container with MicButton overlapping top + waveform area + ChatInput at bottom. Rounded-2xl border",
     "ui", "Custom",
     "relative max-w-xl mx-auto. Container: rounded-2xl border border-gray-200 bg-gray-50 pt-10 pb-3 px-4. MicButton: absolute -top-7 left-1/2 -translate-x-1/2 z-10",
     "critical", "pending", "P2.2,P2.3,P2.5", 0.5),

    ("P2.5", 2, "Home Page", "P2",
     "ChatInput component",
     "Reusable input: '+' button left + text input center + send arrow right. Props: value, onChange, onSend, onAttach, placeholder, variant(home/chat)",
     "ui", "Input,Button",
     "flex items-center gap-2. Plus: Button variant=ghost size=icon text-gray-400. Input: flex-1 bg-transparent border-none text-sm placeholder:text-gray-400 focus:ring-0. Send: w-8 h-8 rounded-full border border-gray-300 flex items-center justify-center. ArrowUp icon 16px gray-500",
     "critical", "pending", None, 0.5),

    ("P2.6", 2, "Home Page", "P2",
     "StudentSelector component",
     "'Student:' label + avatar with green ring + '+' add button. Props: student, students[], onSelect, onAdd",
     "ui", "Avatar,AvatarImage,Button,DropdownMenu",
     "flex items-center gap-2 justify-end. Label: text-[13px] text-gray-500. Avatar: w-9 h-9 ring-2 ring-green-400. Plus: Button variant=ghost size=icon text-gray-400",
     "high", "pending", None, 0.5),

    ("P2.7", 2, "Home Page", "P2",
     "GradeSelector component",
     "'CBSE | Class 10' dropdown. Props: value, options[], onChange",
     "ui", "Select,SelectTrigger,SelectContent,SelectItem",
     "text-sm text-gray-600. Trigger: flex items-center gap-1 hover:text-gray-900. ChevronDown icon 14px",
     "medium", "pending", None, 0.25),

    ("P2.8", 2, "Home Page", "P2",
     "SubjectPill component",
     "Colored pill with icon + label. Props: icon, label, color, isActive, variant(full/icon-only). Desktop: full pill. Mobile: icon-only circle",
     "ui", "Toggle",
     "Desktop: rounded-full border-2 px-4 py-2 flex items-center gap-2 text-sm font-medium. Border+text color = subject color. Active: bg filled, text white. Mobile: w-8 h-8 rounded-full bg-[color] text-white flex items-center justify-center",
     "high", "pending", None, 0.5),

    ("P2.9", 2, "Home Page", "P2",
     "SubjectPills row component",
     "Horizontal row of SubjectPill components. Desktop: full pills. Mobile: All Subjects dropdown + icon circles",
     "ui", "ToggleGroup",
     "flex items-center gap-3 flex-wrap. Subjects: [{name:'All Subjects',color:'gray-700',icon:null}, {name:'Science',color:'red-500',icon:Flask}, {name:'Math',color:'indigo-500',icon:Grid}, {name:'English',color:'teal-500',icon:Type}, {name:'Social',color:'green-500',icon:Globe}, {name:'Hindi',color:'violet-500',icon:Languages}]",
     "high", "pending", "P2.8", 0.25),

    ("P2.10", 2, "Home Page", "P2",
     "TopicCard component",
     "Card with question text + avatar row + learn/quiz buttons. Props: topic{question, learnerCount, learners[]}",
     "ui", "Card,CardContent,Button,Avatar",
     "Card: rounded-xl border border-gray-200 shadow-sm p-6. Question: text-lg font-semibold text-gray-900 mb-4. Buttons row: flex gap-3 mt-4",
     "high", "pending", "P1.4", 0.5),

    ("P2.11", 2, "Home Page", "P2",
     "TopicAvatarRow component",
     "AvatarStack + '+N learnt this topic' text. Props: learners[], count",
     "ui", "Avatar",
     "flex items-center gap-2 mt-3. Avatars: w-7 h-7 -space-x-2. Count: text-[13px] text-gray-500",
     "medium", "pending", "P1.4", 0.25),

    ("P2.12", 2, "Home Page", "P2",
     "LearnButton component",
     "'Learn this topic' outline button",
     "ui", "Button",
     "Button variant=outline. rounded-lg px-5 py-2 text-sm font-medium text-gray-700 border-gray-300",
     "medium", "pending", None, 0.1),

    ("P2.13", 2, "Home Page", "P2",
     "QuizButton component",
     "'Yes, Take a quiz!' green button with Check icon",
     "ui", "Button",
     "rounded-lg px-5 py-2 text-sm font-medium bg-green-500 hover:bg-green-600 text-white. Check icon 16px left of text",
     "medium", "pending", None, 0.1),

    ("P2.14", 2, "Home Page", "P2",
     "ExploreSection component",
     "Container: heading row + SubjectPills + TopicCard list. Props: topics[], subjects[], grades[]",
     "ui", "ScrollArea",
     "max-w-2xl mx-auto mt-12. Header: flex justify-between items-center mb-4. 'Explore': text-lg font-semibold",
     "high", "pending", "P2.7,P2.9,P2.10", 0.5),

    ("P2.15", 2, "Home Page", "P2",
     "HomePage full assembly",
     "Assemble: HeroSection + VoiceInputArea + StudentSelector + ExploreSection. Route: src/app/(home)/page.tsx",
     "ui", "Custom",
     "flex flex-col items-center px-4. Gap between sections. Responsive padding",
     "critical", "pending", "P2.1,P2.4,P2.6,P2.14", 0.5),

    # ═══════════════════════════════════════════════════════════════════════════
    # PHASE 3: Chat/Conversation View Components
    # ═══════════════════════════════════════════════════════════════════════════

    ("P3", 3, "Chat View", None,
     "Phase 3: Chat/Conversation View",
     "Messages, AI responses, TTS, follow-ups, multi-student, notifications",
     "ui", None, None, "critical", "pending", "P2", 10),

    ("P3.1", 3, "Chat View", "P3",
     "UserMessageBubble component",
     "Right-aligned gray bubble + student label + avatar below. Props: message, student",
     "ui", "Avatar",
     "flex flex-col items-end. Bubble: bg-gray-100 rounded-2xl px-5 py-3 max-w-[80%] text-[15px] text-gray-900. Below: flex items-center gap-2 mt-2",
     "high", "pending", None, 0.5),

    ("P3.2", 3, "Chat View", "P3",
     "AIResponseHeader component",
     "MiraLogo icon (28px) + TTS speaker button (28px circle). Flex row gap-2",
     "ui", "Button",
     "flex items-center gap-2 mb-3. TTS btn: w-7 h-7 rounded-full bg-gray-100 hover:bg-gray-200 flex items-center justify-center. Volume2 icon 14px text-gray-600",
     "high", "pending", "P1.1", 0.25),

    ("P3.3", 3, "Chat View", "P3",
     "MarkdownRenderer component",
     "Renders AI response: paragraphs, bullet lists, bold, code. Uses @tailwindcss/typography prose classes",
     "ui", "Custom",
     "prose prose-sm prose-gray max-w-none. p: text-[15px] leading-relaxed text-gray-700. ul: list-disc pl-6. li: mb-1",
     "high", "pending", None, 1),

    ("P3.4", 3, "Chat View", "P3",
     "FollowUpSuggestion component",
     "Clickable text with ArrowUpRight icon. Props: text, onClick. Fills chat input on click",
     "ui", "Button",
     "text-[15px] text-gray-900 hover:underline cursor-pointer py-1 flex items-center gap-1. ArrowUpRight icon 14px",
     "medium", "pending", None, 0.25),

    ("P3.5", 3, "Chat View", "P3",
     "MessageActionBar component",
     "4 icon buttons: copy, thumbs-up, thumbs-down, share. Props: onCopy, onLike, onDislike, onShare",
     "ui", "Button,Tooltip",
     "flex items-center gap-1 mt-3. Each: Button variant=ghost size=icon w-8 h-8. Icons: 16px text-gray-400 hover:text-gray-700",
     "medium", "pending", None, 0.5),

    ("P3.6", 3, "Chat View", "P3",
     "AIResponseBlock component",
     "Full AI response: header + markdown content + follow-ups + action bar. Props: message, suggestions[]",
     "ui", "Custom",
     "flex flex-col items-start max-w-[90%] mb-6",
     "critical", "pending", "P3.2,P3.3,P3.4,P3.5", 0.5),

    ("P3.7", 3, "Chat View", "P3",
     "StudentJoinNotification component",
     "Yellow pill centered in chat. Props: studentName",
     "ui", "Badge",
     "mx-auto bg-amber-100 text-amber-800 rounded-full px-4 py-1.5 text-[13px] font-medium my-2",
     "medium", "pending", None, 0.25),

    ("P3.8", 3, "Chat View", "P3",
     "MultiStudentBar component",
     "'Student:' + stacked avatars with active user highlighted. Props: students[], activeId",
     "ui", "Avatar",
     "flex items-center gap-2 justify-end. Active avatar: ring-2 ring-green-400. Others: ring-2 ring-white",
     "medium", "pending", "P1.4", 0.25),

    ("P3.9", 3, "Chat View", "P3",
     "ChatBottomBar component (chat variant)",
     "MicButton(md) left + pill-shaped input container right. Fixed to bottom",
     "ui", "Input,Button",
     "sticky bottom-0 bg-white border-t border-gray-100 p-4 flex items-center gap-3. Input container: flex-1 rounded-full border border-gray-300 bg-white px-4 h-12 flex items-center",
     "critical", "pending", "P2.2,P2.5", 0.5),

    ("P3.10", 3, "Chat View", "P3",
     "ChatContainer component",
     "Scrollable message area between top bar and bottom bar. Auto-scroll to latest",
     "ui", "ScrollArea",
     "flex-1 overflow-y-auto px-6 py-4 max-w-3xl mx-auto w-full",
     "critical", "pending", None, 0.5),

    ("P3.11", 3, "Chat View", "P3",
     "ChatPage full assembly",
     "Assemble: ChatTopBar + ChatContainer + ChatBottomBar + MultiStudentBar. Route: src/app/chat/[id]/page.tsx",
     "ui", "Custom",
     "flex flex-col h-screen",
     "critical", "pending", "P3.1,P3.6,P3.7,P3.8,P3.9,P3.10", 1),

    # ═══════════════════════════════════════════════════════════════════════════
    # PHASE 4: Voice & Translation Pipeline (Frontend)
    # ═══════════════════════════════════════════════════════════════════════════

    ("P4", 4, "Voice & Translation", None,
     "Phase 4: Voice & Translation Pipeline (Frontend)",
     "Mic recording, STT, translation, TTS - all frontend integration",
     "integration", None, None, "critical", "pending", "P3", 8),

    ("P4.1", 4, "Voice & Translation", "P4",
     "useAudioRecorder hook",
     "Custom React hook: start/stop recording, get audio blob, RMS levels for waveform. Uses MediaRecorder + AnalyserNode",
     "integration", None,
     "getUserMedia({audio:{echoCancellation:true,noiseSuppression:true,autoGainControl:true}})",
     "critical", "pending", None, 1.5),

    ("P4.2", 4, "Voice & Translation", "P4",
     "useTranscription hook",
     "Send audio blob to /api/v1/audio/transcriptions, get text + detected language. Manages loading state",
     "integration", None, None, "critical", "pending", None, 0.5),

    ("P4.3", 4, "Voice & Translation", "P4",
     "useTranslation hook",
     "Send text to /api/v1/translation/text, get translated text. Manages source/target language state",
     "integration", None, None, "critical", "pending", None, 0.5),

    ("P4.4", 4, "Voice & Translation", "P4",
     "useTTS hook",
     "Send text to /api/v1/audio/speech, get audio blob, play via Audio API. Play/pause/stop controls",
     "integration", None, None, "high", "pending", None, 0.5),

    ("P4.5", 4, "Voice & Translation", "P4",
     "VoiceRecordingFlow integration",
     "Wire useAudioRecorder → AudioWaveform display → useTranscription → show text in ChatInput. Full recording UX flow",
     "integration", None, None, "critical", "pending", "P4.1,P4.2", 1),

    ("P4.6", 4, "Voice & Translation", "P4",
     "TranslationDisplay component",
     "Show original text + translated text + language badges. Used in chat messages for multi-language rooms",
     "ui", "Badge",
     "Original: text-sm text-gray-500. Translated: text-base text-gray-900. Lang badge: Badge variant=outline text-xs",
     "high", "pending", "P4.3", 0.5),

    ("P4.7", 4, "Voice & Translation", "P4",
     "TTSPlaybackButton integration",
     "Wire AIResponseHeader speaker button → useTTS hook. Visual state: idle/playing/loading",
     "integration", None,
     "Idle: Volume2 icon gray. Playing: Volume2 icon indigo + pulse. Loading: Loader2 icon animate-spin",
     "high", "pending", "P4.4", 0.5),

    ("P4.8", 4, "Voice & Translation", "P4",
     "Language selection settings",
     "User picks their spoken language + target language(s). Stored in user preferences. Used by STT/translation pipeline",
     "ui", "Select,DropdownMenu",
     None, "high", "pending", None, 0.5),

    # ═══════════════════════════════════════════════════════════════════════════
    # PHASE 5: API Gateway & Backend
    # ═══════════════════════════════════════════════════════════════════════════

    ("P5", 5, "API & Backend", None,
     "Phase 5: API Gateway & Backend",
     "All API routes, handlers, LLM integration, WebSocket",
     "api", None, None, "critical", "pending", None, 12),

    ("P5.1", 5, "API & Backend", "P5",
     "FastAPI unified app with CORS + error handling",
     "Create standalone FastAPI app for MIRA (separate from Open WebUI main.py). CORS for Next.js frontend (localhost:3000)",
     "api", None, None, "critical", "pending", None, 0.5),

    ("P5.2", 5, "API & Backend", "P5",
     "Auth routes: login, register, me, JWT",
     "POST /auth/login, POST /auth/register, GET /auth/me. JWT token creation + validation middleware",
     "api", None, None, "high", "pending", "P5.1", 1),

    ("P5.3", 5, "API & Backend", "P5",
     "Chat CRUD routes",
     "POST /chats, GET /chats, GET /chats/:id, POST /chats/:id/messages, GET /chats/:id/messages",
     "api", None, None, "critical", "pending", "P5.1,P6.3,P6.4", 1.5),

    ("P5.4", 5, "API & Backend", "P5",
     "Translation routes (IndicTrans2)",
     "GET /translation/languages, POST /translation/text, POST /translation/voice, POST /translation/preload. ALREADY BUILT",
     "api", None, None, "critical", "completed", None, 0),

    ("P5.5", 5, "API & Backend", "P5",
     "Audio routes: STT (Whisper) + TTS",
     "POST /audio/transcriptions (Whisper STT), POST /audio/speech (TTS), GET /audio/voices",
     "api", None, None, "critical", "pending", "P5.1", 1),

    ("P5.6", 5, "API & Backend", "P5",
     "Topics/Explore routes",
     "GET /topics, GET /topics/:id, GET /subjects, GET /grades. Seed data for CBSE Class 10 subjects",
     "api", None, None, "high", "pending", "P5.1,P6.5,P6.6", 1),

    ("P5.7", 5, "API & Backend", "P5",
     "Student/User routes",
     "GET /students, POST /students, GET /students/:id",
     "api", None, None, "high", "pending", "P5.1,P6.2", 0.5),

    ("P5.8", 5, "API & Backend", "P5",
     "WebSocket: Socket.IO server + chat room events",
     "Room join/leave, message broadcast, student join notifications, typing indicators",
     "api", None, None, "high", "pending", "P5.1", 1.5),

    ("P5.9", 5, "API & Backend", "P5",
     "LLM integration: LM Studio client + streaming",
     "OpenAI-compatible client for localhost:1234. Chat completion with Sarvam-1/Gemma-2. SSE streaming. Context management",
     "api", None, None, "critical", "pending", "P5.1", 1.5),

    ("P5.10", 5, "API & Backend", "P5",
     "Next.js API proxy routes",
     "Create /api/* proxy routes in Next.js to forward to FastAPI backend. Avoids CORS issues in production",
     "api", None, None, "medium", "pending", "P5.1", 0.5),

    # ═══════════════════════════════════════════════════════════════════════════
    # PHASE 6: Database Models
    # ═══════════════════════════════════════════════════════════════════════════

    ("P6", 6, "Database Models", None,
     "Phase 6: Database Models",
     "SQLAlchemy models for all entities",
     "model", None, None, "critical", "pending", None, 3),

    ("P6.1", 6, "Database Models", "P6",
     "User model",
     "id, email, name, password_hash, avatar_url, preferred_language, created_at",
     "model", None, None, "critical", "pending", None, 0.25),

    ("P6.2", 6, "Database Models", "P6",
     "Student model",
     "id, user_id(FK), name, avatar_url, grade, curriculum, preferred_language, created_at",
     "model", None, None, "critical", "pending", "P6.1", 0.25),

    ("P6.3", 6, "Database Models", "P6",
     "Chat model",
     "id, title, created_by(FK), language_setting, created_at, updated_at",
     "model", None, None, "critical", "pending", "P6.1", 0.25),

    ("P6.4", 6, "Database Models", "P6",
     "Message model",
     "id, chat_id(FK), sender_type(user/ai), sender_id, content, translated_content, language, created_at",
     "model", None, None, "critical", "pending", "P6.3", 0.25),

    ("P6.5", 6, "Database Models", "P6",
     "Topic model",
     "id, question, subject_id(FK), grade, learner_count, created_at",
     "model", None, None, "high", "pending", "P6.6", 0.25),

    ("P6.6", 6, "Database Models", "P6",
     "Subject model",
     "id, name, icon_name, color_hex, display_order",
     "model", None, None, "high", "pending", None, 0.25),

    ("P6.7", 6, "Database Models", "P6",
     "ChatParticipant model",
     "id, chat_id(FK), student_id(FK), joined_at, is_active",
     "model", None, None, "high", "pending", "P6.3,P6.2", 0.25),

    ("P6.8", 6, "Database Models", "P6",
     "TranslationHistory model",
     "id, source_text, translated_text, source_lang, target_lang, user_id(FK), created_at",
     "model", None, None, "medium", "pending", "P6.1", 0.25),

    # ═══════════════════════════════════════════════════════════════════════════
    # PHASE 7: Mobile Responsive
    # ═══════════════════════════════════════════════════════════════════════════

    ("P7", 7, "Mobile Responsive", None,
     "Phase 7: Mobile Responsive Polish",
     "Mobile-specific adjustments and PWA",
     "ui", None, None, "high", "pending", "P3", 4),

    ("P7.1", 7, "Mobile Responsive", "P7",
     "Mobile sidebar Sheet with slide animation",
     "Sheet side=left with smooth slide. Backdrop overlay. Swipe-to-close gesture",
     "ui", "Sheet",
     "SheetContent side=left w-[260px]. Backdrop: bg-black/50",
     "high", "pending", "P1.5", 0.5),

    ("P7.2", 7, "Mobile Responsive", "P7",
     "Mobile home layout adjustments",
     "Full-width stacked layout. Smaller heading (20px). Smaller mic button (48px). Tighter padding",
     "ui", None,
     "px-4. Heading: text-xl md:text-[28px]. Mic: w-12 h-12 md:w-14 md:h-14",
     "high", "pending", None, 0.5),

    ("P7.3", 7, "Mobile Responsive", "P7",
     "Mobile compact subject pills (icon-only circles)",
     "'All Subjects' as dropdown + colored icon circles (32px) instead of full pills",
     "ui", "Select",
     "md:hidden. Circles: w-8 h-8 rounded-full bg-[color] text-white flex items-center justify-center",
     "medium", "pending", "P2.8", 0.5),

    ("P7.4", 7, "Mobile Responsive", "P7",
     "Mobile chat layout (full-screen)",
     "No sidebar visible. Full-screen chat. Bottom input bar with safe-area padding",
     "ui", None,
     "pb-safe. Input bar: pb-[env(safe-area-inset-bottom)]",
     "high", "pending", "P3.11", 0.5),

    ("P7.5", 7, "Mobile Responsive", "P7",
     "Touch-friendly voice recording",
     "Larger tap targets (48px min). Optional hold-to-record. Haptic feedback if available",
     "ui", None, None, "medium", "pending", "P4.1", 0.5),

    ("P7.6", 7, "Mobile Responsive", "P7",
     "PWA manifest + service worker",
     "next-pwa config. manifest.json with MIRA branding. Offline-capable shell",
     "ui", None, None, "medium", "pending", None, 1),
]


def create_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("DROP TABLE IF EXISTS mira_setup_table")
    cursor.execute(SCHEMA)

    now = datetime.now().isoformat()
    for t in TASKS:
        (tid, phase, pname, parent, title, desc, ctype, shadcn, styling, pri, status, deps, hours) = t
        cursor.execute("""
            INSERT INTO mira_setup_table
            (id, phase, phase_name, parent_id, title, description, component_type,
             shadcn_components, styling_notes, priority, status, depends_on, estimated_hours, created_at, updated_at)
            VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
        """, (tid, phase, pname, parent, title, desc, ctype, shadcn, styling, pri, status, deps, hours, now, now))

    conn.commit()

    # Summary
    cursor.execute("SELECT COUNT(*) FROM mira_setup_table WHERE parent_id IS NOT NULL")
    total = cursor.fetchone()[0]
    cursor.execute("SELECT COUNT(*) FROM mira_setup_table WHERE parent_id IS NOT NULL AND status='completed'")
    done = cursor.fetchone()[0]
    cursor.execute("SELECT SUM(estimated_hours) FROM mira_setup_table WHERE parent_id IS NOT NULL")
    hours = cursor.fetchone()[0] or 0

    print(f"\n{'='*65}")
    print(f"  MIRA Setup Table V2 — Next.js + shadcn/ui")
    print(f"{'='*65}")
    print(f"  Total tasks:       {total}")
    print(f"  Completed:         {done}")
    print(f"  Remaining:         {total - done}")
    print(f"  Estimated hours:   {hours:.1f}h")
    print(f"  Database:          {DB_PATH}")
    print(f"{'='*65}\n")

    show_summary(cursor)
    conn.close()


def show_summary(cursor):
    cursor.execute("""
        SELECT phase, phase_name,
               COUNT(*) as total,
               SUM(CASE WHEN status='completed' THEN 1 ELSE 0 END) as done,
               SUM(CASE WHEN status='in_progress' THEN 1 ELSE 0 END) as wip,
               ROUND(SUM(estimated_hours),1) as hours
        FROM mira_setup_table WHERE parent_id IS NOT NULL
        GROUP BY phase ORDER BY phase
    """)
    rows = cursor.fetchall()
    print(f"  {'Phase':<40} {'Tasks':>5} {'Done':>5} {'WIP':>5} {'Hours':>6}")
    print(f"  {'-'*40} {'-'*5} {'-'*5} {'-'*5} {'-'*6}")
    for r in rows:
        phase, name, total, done, wip, hours = r
        left = total - done - wip
        icon = "✅" if left == 0 else "🔨" if wip > 0 else "⬜"
        print(f"  {icon} P{phase}: {name:<33} {total:>5} {done:>5} {wip:>5} {hours:>5.1f}h")

    cursor.execute("SELECT COUNT(*), SUM(CASE WHEN status='completed' THEN 1 ELSE 0 END), ROUND(SUM(estimated_hours),1) FROM mira_setup_table WHERE parent_id IS NOT NULL")
    gt, gd, gh = cursor.fetchone()
    pct = (gd / gt * 100) if gt else 0
    print(f"\n  Overall: {gd}/{gt} ({pct:.1f}%) | Total estimated: {gh}h\n")


def show_phase(n):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""SELECT id, title, shadcn_components, styling_notes, priority, status, estimated_hours
                 FROM mira_setup_table WHERE phase=? AND parent_id IS NOT NULL ORDER BY id""", (n,))
    rows = c.fetchall()
    if not rows:
        print(f"No tasks for phase {n}")
        return
    print(f"\n  Phase {n} Tasks:")
    print(f"  {'ID':<8} {'St':>2} {'Pri':<8} {'Hours':>5} {'shadcn':<30} {'Title'}")
    print(f"  {'-'*8} {'-'*2} {'-'*8} {'-'*5} {'-'*30} {'-'*40}")
    for r in rows:
        tid, title, shadcn, style, pri, status, hrs = r
        icon = {"completed":"✅","in_progress":"🔨","pending":"⬜","blocked":"🚫"}.get(status,"?")
        sc = (shadcn or "-")[:28]
        print(f"  {tid:<8} {icon} {pri:<8} {hrs or 0:>4.1f}h {sc:<30} {title[:50]}")
    conn.close()


def update_status(task_id, new_status):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    now = datetime.now().isoformat()
    completed_at = now if new_status == "completed" else None
    c.execute("UPDATE mira_setup_table SET status=?, updated_at=?, completed_at=COALESCE(?,completed_at) WHERE id=?",
              (new_status, now, completed_at, task_id))
    conn.commit()
    print(f"  Updated {task_id} → {new_status}")
    conn.close()


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args:
        create_db()
    elif args[0] == "status":
        conn = sqlite3.connect(DB_PATH)
        show_summary(conn.cursor())
        conn.close()
    elif args[0] == "phase" and len(args) > 1:
        show_phase(int(args[1]))
    elif args[0] == "done" and len(args) > 1:
        update_status(args[1], "completed")
    elif args[0] == "wip" and len(args) > 1:
        update_status(args[1], "in_progress")
    else:
        print("Usage: python mira_setup_v2.py [status|phase N|done TASK_ID|wip TASK_ID]")
