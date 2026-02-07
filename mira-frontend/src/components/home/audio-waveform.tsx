"use client";

import { cn } from "@/lib/utils";

interface AudioWaveformProps {
  levels?: number[];
  isActive?: boolean;
  className?: string;
}

const DEFAULT_LEVELS = Array.from({ length: 40 }, () => Math.random());

export function AudioWaveform({ levels, isActive = false, className }: AudioWaveformProps) {
  const bars = levels || (isActive ? DEFAULT_LEVELS : []);

  if (!isActive && bars.length === 0) return null;

  return (
    <div className={cn("flex items-center justify-center gap-[3px] h-12", className)}>
      {bars.map((level, i) => (
        <div
          key={i}
          className="w-[2.5px] rounded-full bg-gray-500 transition-all duration-75"
          style={{
            height: `${Math.max(4, level * 40)}px`,
          }}
        />
      ))}
    </div>
  );
}
