// MIRA Database Models - TypeScript types matching backend SQLAlchemy models
// These are used on the frontend for type safety

export interface User {
  id: string;
  email: string;
  name: string;
  avatar_url?: string;
  preferred_language: string;
  created_at: string;
}

export interface Student {
  id: string;
  user_id: string;
  name: string;
  avatar_url?: string;
  grade: string;
  curriculum: string;
  preferred_language: string;
  created_at: string;
}

export interface Chat {
  id: string;
  title: string;
  created_by: string;
  language_setting: string;
  created_at: string;
  updated_at: string;
}

export interface Message {
  id: string;
  chat_id: string;
  sender_type: "user" | "ai";
  sender_id?: string;
  content: string;
  translated_content?: string;
  language: string;
  created_at: string;
}

export interface Topic {
  id: string;
  question: string;
  subject_id: string;
  grade: string;
  learner_count: number;
  created_at: string;
}

export interface Subject {
  id: string;
  name: string;
  icon_name: string;
  color_hex: string;
  display_order: number;
}

export interface ChatParticipant {
  id: string;
  chat_id: string;
  student_id: string;
  joined_at: string;
  is_active: boolean;
}

export interface TranslationHistory {
  id: string;
  source_text: string;
  translated_text: string;
  source_lang: string;
  target_lang: string;
  user_id: string;
  created_at: string;
}
