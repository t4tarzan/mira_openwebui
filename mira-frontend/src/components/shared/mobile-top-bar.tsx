"use client";

import { Menu, Plus } from "lucide-react";
import { Button } from "@/components/ui/button";
import { MiraLogo } from "./mira-logo";

interface MobileTopBarProps {
  onMenuClick?: () => void;
  onNewChat?: () => void;
}

export function MobileTopBar({ onMenuClick, onNewChat }: MobileTopBarProps) {
  return (
    <div className="sticky top-0 z-40 bg-white h-12 flex items-center justify-between px-3 md:hidden">
      <Button variant="ghost" size="icon" className="w-9 h-9" onClick={onMenuClick}>
        <Menu className="w-5 h-5 text-gray-600" />
      </Button>
      <Button variant="ghost" size="icon" className="w-9 h-9" onClick={onNewChat}>
        <Plus className="w-5 h-5 text-gray-600" />
      </Button>
      <MiraLogo showText={false} size="sm" />
    </div>
  );
}
