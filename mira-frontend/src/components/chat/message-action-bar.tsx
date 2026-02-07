"use client";

import { Copy, ThumbsUp, ThumbsDown, RefreshCw, Check } from "lucide-react";
import { useState } from "react";
import { Button } from "@/components/ui/button";
import { cn } from "@/lib/utils";

interface MessageActionBarProps {
  onCopy?: () => void;
  onLike?: () => void;
  onDislike?: () => void;
  onRegenerate?: () => void;
  liked?: "up" | "down" | null;
}

export function MessageActionBar({ onCopy, onLike, onDislike, onRegenerate, liked }: MessageActionBarProps) {
  const [copied, setCopied] = useState(false);

  const handleCopy = () => {
    onCopy?.();
    setCopied(true);
    setTimeout(() => setCopied(false), 1500);
  };

  return (
    <div className="flex items-center gap-1 mt-3">
      <Button variant="ghost" size="icon" className="w-8 h-8 text-gray-400 hover:text-gray-700" onClick={handleCopy}>
        {copied ? <Check className="w-4 h-4 text-green-500" /> : <Copy className="w-4 h-4" />}
      </Button>
      <Button
        variant="ghost"
        size="icon"
        className={cn("w-8 h-8", liked === "up" ? "text-green-500" : "text-gray-400 hover:text-gray-700")}
        onClick={onLike}
      >
        <ThumbsUp className="w-4 h-4" />
      </Button>
      <Button
        variant="ghost"
        size="icon"
        className={cn("w-8 h-8", liked === "down" ? "text-red-500" : "text-gray-400 hover:text-gray-700")}
        onClick={onDislike}
      >
        <ThumbsDown className="w-4 h-4" />
      </Button>
      <Button variant="ghost" size="icon" className="w-8 h-8 text-gray-400 hover:text-gray-700" onClick={onRegenerate}>
        <RefreshCw className="w-4 h-4" />
      </Button>
    </div>
  );
}
