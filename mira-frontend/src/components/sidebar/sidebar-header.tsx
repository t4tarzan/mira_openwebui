"use client";

import { MiraLogo } from "@/components/shared/mira-logo";
import { Button } from "@/components/ui/button";
import { PanelLeftClose, PanelLeft } from "lucide-react";

interface SidebarHeaderProps {
  collapsed?: boolean;
  onToggle?: () => void;
}

export function SidebarHeader({ collapsed, onToggle }: SidebarHeaderProps) {
  return (
    <div className="flex items-center justify-between h-14 px-4">
      <MiraLogo showText={!collapsed} size="md" />
      {onToggle && (
        <Button variant="ghost" size="icon" className="w-8 h-8" onClick={onToggle}>
          {collapsed ? (
            <PanelLeft className="w-4 h-4 text-gray-500" />
          ) : (
            <PanelLeftClose className="w-4 h-4 text-gray-500" />
          )}
        </Button>
      )}
    </div>
  );
}
