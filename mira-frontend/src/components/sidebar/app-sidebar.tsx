"use client";

import { usePathname } from "next/navigation";
import { Compass, Lightbulb, FileText, BookOpen, Plus } from "lucide-react";
import { Button } from "@/components/ui/button";
import { ScrollArea } from "@/components/ui/scroll-area";
import { SidebarHeader } from "./sidebar-header";
import { SidebarNavItem } from "./sidebar-nav-item";
import { SidebarChatItem } from "./sidebar-chat-item";
import { SidebarUserProfile } from "./sidebar-user-profile";
import { cn } from "@/lib/utils";

const NAV_ITEMS = [
  { icon: Compass, label: "Explore", href: "/" },
  { icon: Lightbulb, label: "Topics", href: "/topics" },
  { icon: FileText, label: "Notes", href: "/notes" },
  { icon: BookOpen, label: "Library", href: "/library" },
];

interface Chat {
  id: string;
  title: string;
}

interface AppSidebarProps {
  chats?: Chat[];
  onNewChat?: () => void;
  onSelectChat?: (id: string) => void;
  onClose?: () => void;
  className?: string;
}

const DEMO_CHATS: Chat[] = [
  { id: "1", title: "Vocabulary Drill" },
  { id: "2", title: "Photosynthesis Quiz" },
  { id: "3", title: "Procrastination Tips" },
];

export function AppSidebarContent({
  chats = DEMO_CHATS,
  onNewChat,
  onSelectChat,
  onClose,
  className,
}: AppSidebarProps) {
  const pathname = usePathname();

  return (
    <div className={cn("flex flex-col h-full bg-white", className)}>
      <SidebarHeader onToggle={onClose} />

      {/* Navigation */}
      <div className="px-2 mt-2">
        <p className="text-[11px] text-gray-500 uppercase tracking-wider px-3 mb-2 font-medium">
          Menu Item
        </p>
        <nav className="flex flex-col gap-1">
          {NAV_ITEMS.map((item) => (
            <SidebarNavItem
              key={item.href}
              icon={item.icon}
              label={item.label}
              href={item.href}
              isActive={pathname === item.href}
            />
          ))}
        </nav>
      </div>

      {/* Past Chats */}
      <div className="mt-6 flex-1 flex flex-col min-h-0">
        <div className="flex items-center justify-between px-4 mb-1">
          <p className="text-xs text-gray-500 font-medium">Past Chats</p>
          <Button
            variant="ghost"
            size="icon"
            className="w-6 h-6"
            onClick={onNewChat}
          >
            <Plus className="w-4 h-4 text-gray-400" />
          </Button>
        </div>
        <ScrollArea className="flex-1 px-1">
          <div className="flex flex-col">
            {chats.map((chat) => (
              <SidebarChatItem
                key={chat.id}
                id={chat.id}
                title={chat.title}
                isActive={pathname === `/chat/${chat.id}`}
                onClick={onSelectChat}
              />
            ))}
          </div>
        </ScrollArea>
      </div>

      {/* User Profile */}
      <SidebarUserProfile
        name="Paridhi Mundra"
        email="paridhi@gmail.com"
      />
    </div>
  );
}
