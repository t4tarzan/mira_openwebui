"use client";

import { MicButton } from "./mic-button";
import { AudioWaveform } from "./audio-waveform";
import { ChatInput } from "./chat-input";
import { Badge } from "@/components/ui/badge";
import { Loader2 } from "lucide-react";
import { cn } from "@/lib/utils";

interface VoiceInputAreaProps {
  isRecording?: boolean;
  isProcessing?: boolean;
  originalText?: string;
  translatedText?: string;
  detectedLanguage?: string;
  detectedLanguageName?: string;
  waveformLevels?: number[];
  onMicClick?: () => void;
  onSend?: (text: string, originalText?: string, sourceLang?: string) => void;
  className?: string;
}

export function VoiceInputArea({
  isRecording = false,
  isProcessing = false,
  originalText,
  translatedText,
  detectedLanguage,
  detectedLanguageName,
  waveformLevels,
  onMicClick,
  onSend,
  className,
}: VoiceInputAreaProps) {
  const showLanguageBadge = detectedLanguageName && detectedLanguage && detectedLanguage !== "english";
  const displayText = translatedText || originalText || "";

  const handleSend = (text: string) => {
    onSend?.(text, originalText, detectedLanguage);
  };

  return (
    <div className={cn("relative max-w-2xl mx-auto mt-8 w-full", className)}>
      {/* Mic button overlapping top */}
      <div className="absolute -top-7 left-1/2 -translate-x-1/2 z-10">
        <MicButton isRecording={isRecording} onClick={onMicClick} size="lg" />
      </div>

      {/* Input container */}
      <div className="rounded-2xl border border-gray-200 bg-gray-50 pt-12 px-5 pb-4 min-h-[130px] flex flex-col justify-end">
        {/* Processing indicator */}
        {isProcessing && (
          <div className="flex items-center gap-2 text-sm text-gray-400 mb-3">
            <Loader2 className="w-4 h-4 animate-spin" />
            Transcribing & translating...
          </div>
        )}

        {/* Waveform (visible when recording) */}
        {isRecording && (
          <AudioWaveform levels={waveformLevels} isActive={isRecording} className="mb-3" />
        )}

        {/* Detected language badge + original text */}
        {showLanguageBadge && originalText && !isRecording && (
          <div className="mb-3 flex flex-col gap-1.5">
            <div className="flex items-center gap-2">
              <Badge variant="secondary" className="text-xs font-medium bg-indigo-100 text-indigo-700">
                {detectedLanguageName} detected
              </Badge>
            </div>
            <p className="text-sm text-gray-400 leading-snug">{originalText}</p>
          </div>
        )}

        {/* Text input at bottom */}
        <ChatInput
          value={displayText}
          onSend={handleSend}
          placeholder="Type anything..."
          variant="home"
        />
      </div>
    </div>
  );
}
