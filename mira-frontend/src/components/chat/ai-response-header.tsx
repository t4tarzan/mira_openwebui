"use client";

import { Volume2 } from "lucide-react";
import { Button } from "@/components/ui/button";
import { MiraLogo } from "@/components/shared/mira-logo";

interface AIResponseHeaderProps {
  onPlayTTS?: () => void;
  isPlaying?: boolean;
}

export function AIResponseHeader({ onPlayTTS, isPlaying }: AIResponseHeaderProps) {
  return (
    <div className="flex items-center gap-2 mb-3">
      <MiraLogo showText={false} size="sm" />
      <Button
        variant="ghost"
        size="icon"
        className="w-7 h-7 rounded-full bg-gray-100 hover:bg-gray-200"
        onClick={onPlayTTS}
      >
        <Volume2 className={`w-3.5 h-3.5 ${isPlaying ? "text-mira-active-text" : "text-gray-600"}`} />
      </Button>
    </div>
  );
}
