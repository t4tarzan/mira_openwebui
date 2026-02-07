"use client";

import { useState, useCallback } from "react";

const API_BASE = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8899";

interface TranscriptionResult {
  text: string;
  language: string;
  language_name: string;
  indictrans_code: string | null;
}

interface UseTranscriptionReturn {
  transcription: string;
  detectedLanguage: string;
  isTranscribing: boolean;
  error: string | null;
  transcribe: (audioBlob: Blob) => Promise<TranscriptionResult | null>;
  reset: () => void;
}

export function useTranscription(): UseTranscriptionReturn {
  const [transcription, setTranscription] = useState("");
  const [detectedLanguage, setDetectedLanguage] = useState("");
  const [isTranscribing, setIsTranscribing] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const transcribe = useCallback(async (audioBlob: Blob): Promise<TranscriptionResult | null> => {
    setIsTranscribing(true);
    setError(null);

    try {
      const formData = new FormData();
      formData.append("file", audioBlob, "recording.webm");

      const res = await fetch(`${API_BASE}/voice-translate`, {
        method: "POST",
        body: (() => {
          const fd = new FormData();
          fd.append("file", audioBlob, "recording.webm");
          fd.append("target_lang", "english");
          return fd;
        })(),
      });

      if (!res.ok) {
        throw new Error(`Transcription failed: ${res.status}`);
      }

      const data = await res.json();
      const result: TranscriptionResult = {
        text: data.source_text || "",
        language: data.source_lang || "",
        language_name: data.source_lang_name || "",
        indictrans_code: data.source_lang || null,
      };

      setTranscription(result.text);
      setDetectedLanguage(result.language_name);
      return result;
    } catch (err) {
      const msg = err instanceof Error ? err.message : "Transcription failed";
      setError(msg);
      return null;
    } finally {
      setIsTranscribing(false);
    }
  }, []);

  const reset = useCallback(() => {
    setTranscription("");
    setDetectedLanguage("");
    setError(null);
  }, []);

  return { transcription, detectedLanguage, isTranscribing, error, transcribe, reset };
}
