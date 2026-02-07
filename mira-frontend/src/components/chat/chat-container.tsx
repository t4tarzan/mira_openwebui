"use client";

import { useEffect, useRef } from "react";
import { cn } from "@/lib/utils";

interface ChatContainerProps {
  children: React.ReactNode;
  className?: string;
}

export function ChatContainer({ children, className }: ChatContainerProps) {
  const bottomRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" });
  });

  return (
    <div className={cn("flex-1 overflow-y-auto px-4 md:px-6 py-4 max-w-3xl mx-auto w-full", className)}>
      {children}
      <div ref={bottomRef} />
    </div>
  );
}
