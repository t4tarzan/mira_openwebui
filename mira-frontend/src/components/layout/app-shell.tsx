"use client";

import { useState, useEffect, useCallback } from "react";
import { useRouter } from "next/navigation";
import { Sheet, SheetContent } from "@/components/ui/sheet";
import { AppSidebarContent } from "@/components/sidebar/app-sidebar";
import { MobileTopBar } from "@/components/shared/mobile-top-bar";
import { FloatingUserAvatar } from "@/components/shared/floating-user-avatar";
import { listChats, type ChatSummary } from "@/lib/api/client";

interface AppShellProps {
  children: React.ReactNode;
}

export function AppShell({ children }: AppShellProps) {
  const [sidebarOpen, setSidebarOpen] = useState(false);
  const [chats, setChats] = useState<{ id: string; title: string }[]>([]);
  const router = useRouter();

  const refreshChats = useCallback(async () => {
    try {
      const apiChats = await listChats();
      setChats(apiChats.map((c: ChatSummary) => ({ id: c.id, title: c.title })));
    } catch {
      // API not running — keep whatever we have
    }
  }, []);

  useEffect(() => {
    refreshChats();
    // Refresh chats every 30 seconds (not 5s — reduces server spam)
    const interval = setInterval(refreshChats, 30000);
    return () => clearInterval(interval);
  }, [refreshChats]);

  const handleSelectChat = (id: string) => {
    router.push(`/chat/${id}`);
    setSidebarOpen(false);
  };

  const handleNewChat = () => {
    router.push("/");
    setSidebarOpen(false);
  };

  return (
    <div className="flex h-screen overflow-hidden">
      {/* Desktop sidebar - fixed left */}
      <aside className="hidden md:flex w-[240px] border-r border-gray-200 shrink-0">
        <AppSidebarContent
          chats={chats}
          onSelectChat={handleSelectChat}
          onNewChat={handleNewChat}
        />
      </aside>

      {/* Mobile sidebar - Sheet overlay */}
      <Sheet open={sidebarOpen} onOpenChange={setSidebarOpen}>
        <SheetContent side="left" className="w-[260px] p-0">
          <AppSidebarContent
            chats={chats}
            onSelectChat={handleSelectChat}
            onNewChat={handleNewChat}
            onClose={() => setSidebarOpen(false)}
          />
        </SheetContent>
      </Sheet>

      {/* Main content */}
      <main className="flex-1 flex flex-col min-h-0 overflow-hidden">
        <MobileTopBar
          onMenuClick={() => setSidebarOpen(true)}
          onNewChat={handleNewChat}
        />
        <div className="flex-1 overflow-y-auto">
          {children}
        </div>
      </main>

      {/* Floating user avatar */}
      <FloatingUserAvatar name="Paridhi" />
    </div>
  );
}
