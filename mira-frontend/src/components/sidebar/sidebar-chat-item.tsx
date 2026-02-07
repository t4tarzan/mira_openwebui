"use client";

import { cn } from "@/lib/utils";

interface SidebarChatItemProps {
  title: string;
  id: string;
  isActive?: boolean;
  onClick?: (id: string) => void;
}

export function SidebarChatItem({ title, id, isActive, onClick }: SidebarChatItemProps) {
  return (
    <button
      onClick={() => onClick?.(id)}
      className={cn(
        "w-full text-left text-sm text-gray-700 px-4 py-2 rounded-md hover:bg-gray-100 truncate transition-colors",
        isActive && "bg-gray-100 font-medium"
      )}
    >
      {title}
    </button>
  );
}
