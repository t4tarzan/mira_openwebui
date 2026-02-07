"use client";

import { useState, useCallback } from "react";

const API_BASE = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8899";

interface TranslationResult {
  source_text: string;
  source_lang: string;
  source_lang_name: string;
  translated_text: string;
  target_lang: string;
  target_lang_name: string;
  timings: { translation_ms: number };
}

interface UseTranslationReturn {
  translatedText: string;
  isTranslating: boolean;
  error: string | null;
  translate: (text: string, sourceLang: string, targetLang: string) => Promise<TranslationResult | null>;
  reset: () => void;
}

export function useTranslation(): UseTranslationReturn {
  const [translatedText, setTranslatedText] = useState("");
  const [isTranslating, setIsTranslating] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const translate = useCallback(
    async (text: string, sourceLang: string, targetLang: string): Promise<TranslationResult | null> => {
      setIsTranslating(true);
      setError(null);

      try {
        const res = await fetch(`${API_BASE}/translate`, {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            text,
            source_lang: sourceLang,
            target_lang: targetLang,
          }),
        });

        if (!res.ok) {
          throw new Error(`Translation failed: ${res.status}`);
        }

        const data: TranslationResult = await res.json();
        setTranslatedText(data.translated_text);
        return data;
      } catch (err) {
        const msg = err instanceof Error ? err.message : "Translation failed";
        setError(msg);
        return null;
      } finally {
        setIsTranslating(false);
      }
    },
    []
  );

  const reset = useCallback(() => {
    setTranslatedText("");
    setError(null);
  }, []);

  return { translatedText, isTranslating, error, translate, reset };
}
