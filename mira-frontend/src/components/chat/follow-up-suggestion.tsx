"use client";

import { ArrowUpRight } from "lucide-react";

interface FollowUpSuggestionProps {
  text: string;
  onClick?: (text: string) => void;
}

export function FollowUpSuggestion({ text, onClick }: FollowUpSuggestionProps) {
  return (
    <button
      onClick={() => onClick?.(text)}
      className="text-[15px] text-gray-900 hover:underline cursor-pointer py-1 flex items-center gap-1 text-left"
    >
      {text}
      <ArrowUpRight className="w-3.5 h-3.5 shrink-0" />
    </button>
  );
}
