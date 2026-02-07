"use client";

import { useState } from "react";
import { Plus, ArrowUp } from "lucide-react";
import { Button } from "@/components/ui/button";
import { cn } from "@/lib/utils";

interface ChatInputProps {
  value?: string;
  onChange?: (value: string) => void;
  onSend?: (value: string) => void;
  onAttach?: () => void;
  placeholder?: string;
  variant?: "home" | "chat";
  className?: string;
}

export function ChatInput({
  value: controlledValue,
  onChange,
  onSend,
  onAttach,
  placeholder = "Type anything...",
  variant = "home",
  className,
}: ChatInputProps) {
  const [internalValue, setInternalValue] = useState("");
  const value = controlledValue ?? internalValue;

  const handleChange = (v: string) => {
    setInternalValue(v);
    onChange?.(v);
  };

  const handleSend = () => {
    if (!value.trim()) return;
    onSend?.(value.trim());
    setInternalValue("");
  };

  const handleKeyDown = (e: React.KeyboardEvent) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      handleSend();
    }
  };

  return (
    <div
      className={cn(
        "flex items-center gap-2",
        variant === "chat"
          ? "rounded-full border border-gray-300 bg-white px-4 h-12"
          : "",
        className
      )}
    >
      <Button
        variant="ghost"
        size="icon"
        className="w-8 h-8 shrink-0"
        onClick={onAttach}
      >
        <Plus className="w-5 h-5 text-gray-400" />
      </Button>
      <input
        type="text"
        value={value}
        onChange={(e) => handleChange(e.target.value)}
        onKeyDown={handleKeyDown}
        placeholder={placeholder}
        className="flex-1 bg-transparent border-none text-sm text-gray-900 placeholder:text-gray-400 focus:outline-none focus:ring-0"
      />
      <button
        onClick={handleSend}
        className={cn(
          "w-8 h-8 rounded-full border flex items-center justify-center shrink-0 transition-colors",
          value.trim()
            ? "border-gray-900 bg-gray-900 text-white"
            : "border-gray-300 text-gray-400"
        )}
      >
        <ArrowUp className="w-4 h-4" />
      </button>
    </div>
  );
}
