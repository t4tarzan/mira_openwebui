"use client";

import { useState, useCallback, useEffect } from "react";
import { useAudioRecorder } from "./use-audio-recorder";

const API_BASE = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8899";

interface VoiceTranslateResult {
  source_text: string;
  source_lang: string;
  source_lang_name: string;
  translated_text: string;
  target_lang: string;
}

interface UseVoiceFlowReturn {
  isRecording: boolean;
  isProcessing: boolean;
  originalText: string;
  translatedText: string;
  detectedLanguage: string;
  detectedLanguageName: string;
  levels: number[];
  error: string | null;
  toggleRecording: () => void;
  reset: () => void;
}

export function useVoiceFlow(): UseVoiceFlowReturn {
  const recorder = useAudioRecorder();
  const [isProcessing, setIsProcessing] = useState(false);
  const [originalText, setOriginalText] = useState("");
  const [translatedText, setTranslatedText] = useState("");
  const [detectedLanguage, setDetectedLanguage] = useState("");
  const [detectedLanguageName, setDetectedLanguageName] = useState("");
  const [error, setError] = useState<string | null>(null);

  // When recording stops and we have a blob, send to voice-translate API
  useEffect(() => {
    if (!recorder.isRecording && recorder.audioBlob) {
      processAudio(recorder.audioBlob);
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [recorder.isRecording, recorder.audioBlob]);

  const processAudio = async (blob: Blob) => {
    setIsProcessing(true);
    setError(null);

    try {
      const formData = new FormData();
      formData.append("file", blob, "recording.webm");
      formData.append("target_lang", "english");

      const res = await fetch(`${API_BASE}/api/v1/translation/voice`, {
        method: "POST",
        body: formData,
      });

      if (!res.ok) {
        // Fallback: try transcription-only endpoint
        const fd2 = new FormData();
        fd2.append("file", blob, "recording.webm");
        const res2 = await fetch(`${API_BASE}/api/v1/audio/transcriptions`, {
          method: "POST",
          body: fd2,
        });
        if (res2.ok) {
          const data = await res2.json();
          setOriginalText(data.text || "");
          setTranslatedText(data.text || "");
          setDetectedLanguage(data.language || "english");
          setDetectedLanguageName(data.language_name || "English");
        } else {
          throw new Error(`Voice processing failed: ${res.status}`);
        }
        return;
      }

      const data: VoiceTranslateResult = await res.json();
      setOriginalText(data.source_text);
      setTranslatedText(data.translated_text);
      setDetectedLanguage(data.source_lang);
      setDetectedLanguageName(data.source_lang_name);
    } catch (err) {
      const msg = err instanceof Error ? err.message : "Voice processing failed";
      setError(msg);
    } finally {
      setIsProcessing(false);
    }
  };

  const toggleRecording = useCallback(() => {
    if (recorder.isRecording) {
      recorder.stopRecording();
    } else {
      setOriginalText("");
      setTranslatedText("");
      setDetectedLanguage("");
      setDetectedLanguageName("");
      setError(null);
      recorder.startRecording();
    }
  }, [recorder]);

  const reset = useCallback(() => {
    recorder.cancelRecording();
    setOriginalText("");
    setTranslatedText("");
    setDetectedLanguage("");
    setDetectedLanguageName("");
    setError(null);
  }, [recorder]);

  return {
    isRecording: recorder.isRecording,
    isProcessing,
    originalText,
    translatedText,
    detectedLanguage,
    detectedLanguageName,
    levels: recorder.levels,
    error,
    toggleRecording,
    reset,
  };
}
