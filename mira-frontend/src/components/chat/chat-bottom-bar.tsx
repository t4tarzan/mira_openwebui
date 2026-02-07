"use client";

import { MicButton } from "@/components/home/mic-button";
import { ChatInput } from "@/components/home/chat-input";
import { Badge } from "@/components/ui/badge";
import { Loader2 } from "lucide-react";

interface ChatBottomBarProps {
  isRecording?: boolean;
  isProcessing?: boolean;
  detectedLanguageName?: string;
  originalText?: string;
  onMicClick?: () => void;
  onSend?: (text: string) => void;
  defaultValue?: string;
}

export function ChatBottomBar({
  isRecording,
  isProcessing,
  detectedLanguageName,
  originalText,
  onMicClick,
  onSend,
  defaultValue,
}: ChatBottomBarProps) {
  const showLangInfo = detectedLanguageName && originalText && detectedLanguageName !== "English";

  return (
    <div className="sticky bottom-0 bg-white border-t border-gray-100">
      {/* Language detection info */}
      {showLangInfo && (
        <div className="px-4 pt-2 pb-1 flex items-center gap-2">
          <Badge variant="secondary" className="text-[10px] px-1.5 py-0 bg-indigo-100 text-indigo-600">
            {detectedLanguageName}
          </Badge>
          <span className="text-xs text-gray-400 truncate">{originalText}</span>
        </div>
      )}
      {isProcessing && (
        <div className="px-4 pt-2 pb-1 flex items-center gap-2 text-xs text-gray-400">
          <Loader2 className="w-3 h-3 animate-spin" />
          Transcribing & translating...
        </div>
      )}
      <div className="p-4 flex items-center gap-3">
        <MicButton isRecording={isRecording} onClick={onMicClick} size="md" />
        <div className="flex-1">
          <ChatInput
            value={defaultValue}
            onSend={onSend}
            placeholder="Type anything..."
            variant="chat"
          />
        </div>
      </div>
    </div>
  );
}
