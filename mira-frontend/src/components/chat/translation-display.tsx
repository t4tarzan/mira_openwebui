"use client";

import { Badge } from "@/components/ui/badge";

interface TranslationDisplayProps {
  originalText: string;
  translatedText: string;
  sourceLang: string;
  targetLang: string;
}

export function TranslationDisplay({
  originalText,
  translatedText,
  sourceLang,
  targetLang,
}: TranslationDisplayProps) {
  return (
    <div className="space-y-1">
      <div className="flex items-center gap-2">
        <Badge variant="outline" className="text-xs">{sourceLang}</Badge>
        <span className="text-sm text-gray-500">{originalText}</span>
      </div>
      <div className="flex items-center gap-2">
        <Badge variant="outline" className="text-xs">{targetLang}</Badge>
        <span className="text-base text-gray-900">{translatedText}</span>
      </div>
    </div>
  );
}
