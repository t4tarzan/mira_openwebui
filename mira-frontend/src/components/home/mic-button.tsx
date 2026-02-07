"use client";

import { Mic } from "lucide-react";
import { cn } from "@/lib/utils";

interface MicButtonProps {
  isRecording?: boolean;
  onClick?: () => void;
  size?: "lg" | "md";
  className?: string;
}

export function MicButton({ isRecording, onClick, size = "lg", className }: MicButtonProps) {
  return (
    <button
      onClick={onClick}
      className={cn(
        "rounded-full bg-mira-navy hover:bg-slate-800 text-white flex items-center justify-center shadow-lg transition-all",
        size === "lg" ? "w-14 h-14" : "w-11 h-11",
        isRecording && "ring-4 ring-slate-300 animate-pulse",
        className
      )}
    >
      <Mic className={cn(size === "lg" ? "w-6 h-6" : "w-5 h-5")} />
    </button>
  );
}
