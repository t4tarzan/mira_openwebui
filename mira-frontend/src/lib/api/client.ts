const API_BASE = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8899";

async function request<T>(path: string, options?: RequestInit): Promise<T> {
  const res = await fetch(`${API_BASE}${path}`, {
    ...options,
    headers: {
      "Content-Type": "application/json",
      ...options?.headers,
    },
  });
  if (!res.ok) {
    const text = await res.text().catch(() => "");
    throw new Error(`API ${res.status}: ${text}`);
  }
  return res.json();
}

// ─── Auth ───────────────────────────────────────────────────────────────────

export async function login(email: string, password: string) {
  return request<{ token: string; user: Record<string, string> }>("/api/v1/auth/login", {
    method: "POST",
    body: JSON.stringify({ email, password }),
  });
}

export async function getMe() {
  return request<Record<string, string>>("/api/v1/auth/me");
}

// ─── Chats ──────────────────────────────────────────────────────────────────

export interface ChatSummary {
  id: string;
  title: string;
  created_by: string;
  language_setting: string;
  created_at: string;
  updated_at: string;
}

export interface MessageData {
  id: string;
  chat_id: string;
  sender_type: "user" | "ai";
  sender_id?: string;
  content: string;
  translated_content?: string;
  language: string;
  created_at: string;
}

export async function createChat(title: string, languageSetting = "english,hindi,tamil") {
  return request<ChatSummary>("/api/v1/chats", {
    method: "POST",
    body: JSON.stringify({ title, language_setting: languageSetting }),
  });
}

export async function listChats() {
  return request<ChatSummary[]>("/api/v1/chats");
}

export async function getChat(chatId: string) {
  return request<ChatSummary>(`/api/v1/chats/${chatId}`);
}

export async function sendMessage(
  chatId: string,
  content: string,
  language = "english",
  originalText?: string,
  sourceLanguage?: string
) {
  return request<{ user_message: MessageData & { translated_content?: string }; ai_response?: MessageData & { translated_content?: string; target_language?: string } }>(
    `/api/v1/chats/${chatId}/messages`,
    {
      method: "POST",
      body: JSON.stringify({
        content,
        original_text: originalText || "",
        sender_type: "user",
        language,
        source_language: sourceLanguage || "",
      }),
    }
  );
}

export async function getMessages(chatId: string, limit = 50) {
  return request<MessageData[]>(`/api/v1/chats/${chatId}/messages?limit=${limit}`);
}

// ─── Topics ─────────────────────────────────────────────────────────────────

export interface TopicData {
  id: string;
  question: string;
  subject_id: string;
  subject_name?: string;
  subject_color?: string;
  grade: string;
  learner_count: number;
}

export async function listTopics(subject?: string, grade = "Class 10") {
  const params = new URLSearchParams({ grade });
  if (subject && subject !== "All Subjects") params.set("subject", subject);
  return request<TopicData[]>(`/api/v1/topics?${params}`);
}

export interface SubjectData {
  id: string;
  name: string;
  icon_name: string;
  color_hex: string;
  display_order: number;
}

export async function listSubjects() {
  return request<SubjectData[]>("/api/v1/subjects");
}

// ─── Students ───────────────────────────────────────────────────────────────

export interface StudentData {
  id: string;
  user_id: string;
  name: string;
  avatar_url?: string;
  grade: string;
  curriculum: string;
  preferred_language: string;
}

export async function listStudents() {
  return request<StudentData[]>("/api/v1/students");
}

export async function createStudent(name: string, grade = "Class 10") {
  return request<StudentData>("/api/v1/students", {
    method: "POST",
    body: JSON.stringify({ name, grade }),
  });
}

// ─── Translation ────────────────────────────────────────────────────────────

export async function translateText(text: string, sourceLang: string, targetLang: string) {
  return request<{
    source_text: string;
    translated_text: string;
    target_lang: string;
    timings: { translation_ms: number };
  }>("/api/v1/translation/text", {
    method: "POST",
    body: JSON.stringify({ text, source_lang: sourceLang, target_lang: targetLang }),
  });
}

export async function translateVoice(audioBlob: Blob, targetLang = "english") {
  const formData = new FormData();
  formData.append("file", audioBlob, "recording.webm");
  formData.append("target_lang", targetLang);

  const res = await fetch(`${API_BASE}/api/v1/translation/voice`, {
    method: "POST",
    body: formData,
  });
  if (!res.ok) throw new Error(`Voice translate failed: ${res.status}`);
  return res.json();
}

// ─── Health ─────────────────────────────────────────────────────────────────

export async function healthCheck() {
  return request<{ status: string; services: Record<string, unknown> }>("/api/v1/health");
}
