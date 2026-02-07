"use client";

import { useState, useEffect, useCallback, use } from "react";
import { useSearchParams } from "next/navigation";
import { DesktopTopBar } from "@/components/shared/desktop-top-bar";
import { ChatContainer } from "@/components/chat/chat-container";
import { UserMessageBubble } from "@/components/chat/user-message-bubble";
import { AIResponseBlock } from "@/components/chat/ai-response-block";
import { StudentJoinNotification } from "@/components/chat/student-join-notification";
import { ChatBottomBar } from "@/components/chat/chat-bottom-bar";
import { MultiStudentBar } from "@/components/chat/multi-student-bar";
import { useTTS } from "@/lib/hooks/use-tts";
import { useVoiceFlow } from "@/lib/hooks/use-voice-flow";
import { sendMessage, getMessages, type MessageData } from "@/lib/api/client";

const DEMO_STUDENTS = [
  { id: "1", name: "Paridhi" },
];

interface UIMessage {
  id: string;
  type: "user" | "ai" | "notification";
  content: string;
  originalText?: string;
  sourceLanguage?: string;
  sourceLanguageName?: string;
  translatedContent?: string;
  targetLanguage?: string;
  studentName?: string;
  suggestions?: string[];
}

function generateSuggestions(content: string): string[] {
  const lines = content.split("\n").filter((l) => l.trim().length > 10);
  if (lines.length < 2) return [];
  return [
    "Tell me more about this",
    "Can you explain with an example?",
    "Give me a quiz on this topic",
  ];
}

export default function ChatPage({ params }: { params: Promise<{ id: string }> }) {
  const { id: chatId } = use(params);
  const searchParams = useSearchParams();
  const [messages, setMessages] = useState<UIMessage[]>([]);
  const [inputValue, setInputValue] = useState("");
  const [isSending, setIsSending] = useState(false);
  const [activeSourceLang, setActiveSourceLang] = useState("");
  const [activeSourceLangName, setActiveSourceLangName] = useState("");
  const tts = useTTS();
  const voice = useVoiceFlow();

  // Load initial messages or handle ?q= param
  useEffect(() => {
    const initialQuery = searchParams.get("q");

    async function loadMessages() {
      try {
        const apiMessages = await getMessages(chatId);
        if (apiMessages.length > 0) {
          const uiMsgs: UIMessage[] = apiMessages.map((m: MessageData) => ({
            id: m.id,
            type: m.sender_type === "ai" ? "ai" as const : "user" as const,
            content: m.content,
            translatedContent: m.translated_content || undefined,
            sourceLanguage: m.language,
            studentName: m.sender_type === "user" ? "Student" : undefined,
            suggestions: m.sender_type === "ai" ? generateSuggestions(m.content) : undefined,
          }));
          setMessages(uiMsgs);
          return;
        }
      } catch {
        // API not available
      }

      if (initialQuery) {
        const userMsg: UIMessage = {
          id: `u-${Date.now()}`,
          type: "user",
          content: initialQuery,
          studentName: "Student",
        };
        setMessages([userMsg]);
        handleSendToAPI(initialQuery);
      }
    }

    loadMessages();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [chatId]);

  // When voice translation completes, populate input
  useEffect(() => {
    if (voice.translatedText && !voice.isRecording && !voice.isProcessing) {
      setInputValue(voice.translatedText);
      setActiveSourceLang(voice.detectedLanguage);
      setActiveSourceLangName(voice.detectedLanguageName);
    }
  }, [voice.translatedText, voice.isRecording, voice.isProcessing, voice.detectedLanguage, voice.detectedLanguageName]);

  const handleSendToAPI = useCallback(async (
    text: string,
    originalText?: string,
    sourceLang?: string
  ) => {
    setIsSending(true);
    try {
      const result = await sendMessage(chatId, text, "english", originalText, sourceLang);
      if (result.ai_response) {
        const aiMsg: UIMessage = {
          id: result.ai_response.id,
          type: "ai",
          content: result.ai_response.content,
          translatedContent: result.ai_response.translated_content || undefined,
          targetLanguage: result.ai_response.target_language || undefined,
          suggestions: generateSuggestions(result.ai_response.content),
        };
        setMessages((prev) => [...prev, aiMsg]);
      }
    } catch {
      const aiMsg: UIMessage = {
        id: `ai-${Date.now()}`,
        type: "ai",
        content: `I'd be happy to help you with "${text}"!\n\nTo get real AI responses, please start the MIRA API server:\n• Run: python mira_api_server.py\n• Make sure LM Studio is running on localhost:1234`,
        suggestions: ["Tell me more", "Give me an example", "Take a quiz"],
      };
      setMessages((prev) => [...prev, aiMsg]);
    } finally {
      setIsSending(false);
    }
  }, [chatId]);

  const handleSend = useCallback(async (text: string) => {
    if (!text.trim() || isSending) return;

    const originalText = activeSourceLang && activeSourceLang !== "english" ? voice.originalText : undefined;
    const sourceLang = activeSourceLang || undefined;
    const sourceLangName = activeSourceLangName || undefined;

    const userMsg: UIMessage = {
      id: `u-${Date.now()}`,
      type: "user",
      content: text,
      originalText,
      sourceLanguage: sourceLang,
      sourceLanguageName: sourceLangName,
      studentName: "Paridhi",
    };
    setMessages((prev) => [...prev, userMsg]);
    setInputValue("");
    setActiveSourceLang("");
    setActiveSourceLangName("");
    voice.reset();

    await handleSendToAPI(text, originalText, sourceLang);
  }, [isSending, handleSendToAPI, activeSourceLang, activeSourceLangName, voice]);

  const handleSuggestionClick = useCallback((text: string) => {
    handleSend(text);
  }, [handleSend]);

  const handlePlayTTS = useCallback((content: string, lang?: string) => {
    if (tts.isPlaying) {
      tts.stop();
    } else {
      tts.speak(content, lang);
    }
  }, [tts]);

  const handleCopy = useCallback((content: string) => {
    navigator.clipboard.writeText(content).catch(() => {});
  }, []);

  return (
    <div className="flex flex-col h-full">
      <DesktopTopBar />

      <ChatContainer>
        {messages.map((msg) => {
          if (msg.type === "user") {
            return (
              <UserMessageBubble
                key={msg.id}
                text={msg.content}
                originalText={msg.originalText}
                sourceLanguage={msg.sourceLanguage}
                sourceLanguageName={msg.sourceLanguageName}
                studentName={msg.studentName}
              />
            );
          }
          if (msg.type === "ai") {
            return (
              <AIResponseBlock
                key={msg.id}
                content={msg.content}
                translatedContent={msg.translatedContent}
                targetLanguage={msg.targetLanguage}
                suggestions={msg.suggestions}
                onSuggestionClick={handleSuggestionClick}
                onPlayTTS={() => handlePlayTTS(msg.content, "en")}
                onPlayTranslatedTTS={msg.translatedContent ? () => handlePlayTTS(msg.translatedContent!, msg.targetLanguage) : undefined}
                onCopy={() => handleCopy(msg.content)}
              />
            );
          }
          if (msg.type === "notification") {
            return (
              <StudentJoinNotification key={msg.id} studentName={msg.content} />
            );
          }
          return null;
        })}
        {isSending && (
          <div className="flex items-center gap-2 text-sm text-gray-400 mb-4">
            <div className="w-2 h-2 rounded-full bg-indigo-400 animate-pulse" />
            MIRA is thinking...
          </div>
        )}
      </ChatContainer>

      <ChatBottomBar
        isRecording={voice.isRecording}
        isProcessing={voice.isProcessing}
        detectedLanguageName={voice.detectedLanguageName}
        originalText={voice.originalText}
        onMicClick={voice.toggleRecording}
        onSend={handleSend}
        defaultValue={inputValue}
      />
      <MultiStudentBar students={DEMO_STUDENTS} activeId="1" />
    </div>
  );
}
