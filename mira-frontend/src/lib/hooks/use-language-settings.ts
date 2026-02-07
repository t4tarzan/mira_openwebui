"use client";

import { useState, useCallback } from "react";

export interface LanguageOption {
  code: string;
  name: string;
  nativeName: string;
}

const SUPPORTED_LANGUAGES: LanguageOption[] = [
  { code: "english", name: "English", nativeName: "English" },
  { code: "hindi", name: "Hindi", nativeName: "हिंदी" },
  { code: "tamil", name: "Tamil", nativeName: "தமிழ்" },
  { code: "bengali", name: "Bengali", nativeName: "বাংলা" },
  { code: "telugu", name: "Telugu", nativeName: "తెలుగు" },
  { code: "marathi", name: "Marathi", nativeName: "मराठी" },
  { code: "gujarati", name: "Gujarati", nativeName: "ગુજરાતી" },
  { code: "kannada", name: "Kannada", nativeName: "ಕನ್ನಡ" },
  { code: "malayalam", name: "Malayalam", nativeName: "മലയാളം" },
  { code: "punjabi", name: "Punjabi", nativeName: "ਪੰਜਾਬੀ" },
  { code: "odia", name: "Odia", nativeName: "ଓଡ଼ିଆ" },
  { code: "assamese", name: "Assamese", nativeName: "অসমীয়া" },
];

interface UseLanguageSettingsReturn {
  spokenLanguage: string;
  targetLanguages: string[];
  allLanguages: LanguageOption[];
  setSpokenLanguage: (lang: string) => void;
  toggleTargetLanguage: (lang: string) => void;
  activeLanguageNames: string[];
}

export function useLanguageSettings(): UseLanguageSettingsReturn {
  const [spokenLanguage, setSpokenLanguage] = useState("english");
  const [targetLanguages, setTargetLanguages] = useState<string[]>(["hindi", "tamil"]);

  const toggleTargetLanguage = useCallback((lang: string) => {
    setTargetLanguages((prev) =>
      prev.includes(lang) ? prev.filter((l) => l !== lang) : [...prev, lang]
    );
  }, []);

  const activeLanguageNames = [spokenLanguage, ...targetLanguages].map((code) => {
    const lang = SUPPORTED_LANGUAGES.find((l) => l.code === code);
    return lang?.nativeName || code;
  });

  return {
    spokenLanguage,
    targetLanguages,
    allLanguages: SUPPORTED_LANGUAGES,
    setSpokenLanguage,
    toggleTargetLanguage,
    activeLanguageNames,
  };
}
