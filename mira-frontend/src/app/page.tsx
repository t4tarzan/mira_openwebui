"use client";

import { useRouter } from "next/navigation";
import { useCallback } from "react";
import { HeroSection } from "@/components/home/hero-section";
import { VoiceInputArea } from "@/components/home/voice-input-area";
import { StudentSelector } from "@/components/home/student-selector";
import { ExploreSection } from "@/components/home/explore-section";
import { useVoiceFlow } from "@/lib/hooks/use-voice-flow";
import { createChat, sendMessage } from "@/lib/api/client";

export default function HomePage() {
  const router = useRouter();
  const voice = useVoiceFlow();

  const handleSend = useCallback(async (text: string, originalText?: string, sourceLang?: string) => {
    try {
      const chat = await createChat(text.slice(0, 60));
      await sendMessage(chat.id, text, "english", originalText, sourceLang);
      router.push(`/chat/${chat.id}`);
    } catch {
      // API not running — create a local demo chat
      const demoId = `demo-${Date.now()}`;
      router.push(`/chat/${demoId}?q=${encodeURIComponent(text)}`);
    }
  }, [router]);

  const handleTopicLearn = useCallback(async (question: string) => {
    await handleSend(question);
  }, [handleSend]);

  const handleTopicQuiz = useCallback(async (question: string) => {
    await handleSend(`Take a quiz on: ${question}`);
  }, [handleSend]);

  return (
    <div className="flex flex-col px-6 md:px-10 pb-12 max-w-3xl mx-auto w-full">
      <HeroSection />
      <VoiceInputArea
        isRecording={voice.isRecording}
        isProcessing={voice.isProcessing}
        originalText={voice.originalText}
        translatedText={voice.translatedText}
        detectedLanguage={voice.detectedLanguage}
        detectedLanguageName={voice.detectedLanguageName}
        waveformLevels={voice.levels}
        onMicClick={voice.toggleRecording}
        onSend={handleSend}
      />
      <StudentSelector className="mt-3 max-w-2xl w-full self-end" />
      <ExploreSection onLearn={handleTopicLearn} onQuiz={handleTopicQuiz} />
    </div>
  );
}
