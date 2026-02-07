"use client";

import { useState, useCallback } from "react";
import { AIResponseHeader } from "./ai-response-header";
import { MarkdownRenderer } from "./markdown-renderer";
import { FollowUpSuggestion } from "./follow-up-suggestion";
import { MessageActionBar } from "./message-action-bar";
import { Badge } from "@/components/ui/badge";
import { ChevronDown, ChevronUp } from "lucide-react";

interface AIResponseBlockProps {
  content: string;
  translatedContent?: string;
  targetLanguage?: string;
  suggestions?: string[];
  onPlayTTS?: () => void;
  onPlayTranslatedTTS?: () => void;
  onSuggestionClick?: (text: string) => void;
  onCopy?: () => void;
  onRegenerate?: () => void;
}

export function AIResponseBlock({
  content,
  translatedContent,
  targetLanguage,
  suggestions = [],
  onPlayTTS,
  onPlayTranslatedTTS,
  onSuggestionClick,
  onCopy,
  onRegenerate,
}: AIResponseBlockProps) {
  const [liked, setLiked] = useState<"up" | "down" | null>(null);
  const [showTranslation, setShowTranslation] = useState(!!translatedContent);

  const handleCopy = useCallback(() => {
    navigator.clipboard.writeText(content).catch(() => {});
    onCopy?.();
  }, [content, onCopy]);

  return (
    <div className="flex flex-col items-start max-w-[90%] mb-6">
      <AIResponseHeader onPlayTTS={onPlayTTS} />
      <MarkdownRenderer content={content} />

      {/* Translated response */}
      {translatedContent && targetLanguage && (
        <div className="mt-3 w-full">
          <button
            onClick={() => setShowTranslation(!showTranslation)}
            className="flex items-center gap-1.5 text-xs text-indigo-600 hover:text-indigo-800 mb-1.5"
          >
            <Badge variant="secondary" className="text-[10px] px-1.5 py-0 bg-indigo-100 text-indigo-600">
              {targetLanguage}
            </Badge>
            {showTranslation ? "Hide translation" : "Show translation"}
            {showTranslation ? <ChevronUp className="w-3 h-3" /> : <ChevronDown className="w-3 h-3" />}
          </button>
          {showTranslation && (
            <div className="bg-indigo-50/50 rounded-lg px-4 py-3 border border-indigo-100">
              <p className="text-[14px] text-gray-700 leading-relaxed whitespace-pre-wrap">{translatedContent}</p>
              {onPlayTranslatedTTS && (
                <button
                  onClick={onPlayTranslatedTTS}
                  className="mt-2 text-xs text-indigo-500 hover:text-indigo-700 flex items-center gap-1"
                >
                  🔊 Play in {targetLanguage}
                </button>
              )}
            </div>
          )}
        </div>
      )}

      {suggestions.length > 0 && (
        <div className="mt-3 flex flex-col">
          {suggestions.map((s, i) => (
            <FollowUpSuggestion key={i} text={s} onClick={onSuggestionClick} />
          ))}
        </div>
      )}
      <MessageActionBar
        onCopy={handleCopy}
        onLike={() => setLiked(liked === "up" ? null : "up")}
        onDislike={() => setLiked(liked === "down" ? null : "down")}
        onRegenerate={onRegenerate}
        liked={liked}
      />
    </div>
  );
}
