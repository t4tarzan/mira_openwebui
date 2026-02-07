"use client";

import { MoreHorizontal } from "lucide-react";
import { Button } from "@/components/ui/button";
import { LanguageIndicator } from "./language-indicator";

interface DesktopTopBarProps {
  onMenuClick?: () => void;
}

export function DesktopTopBar({ onMenuClick }: DesktopTopBarProps) {
  return (
    <div className="sticky top-0 z-40 bg-white border-b border-gray-200 h-14 hidden md:flex items-center justify-end px-6 gap-4">
      <LanguageIndicator />
      <Button variant="ghost" size="icon" className="w-8 h-8" onClick={onMenuClick}>
        <MoreHorizontal className="w-5 h-5 text-gray-500" />
      </Button>
    </div>
  );
}
