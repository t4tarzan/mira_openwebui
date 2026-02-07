"use client";

import Link from "next/link";
import { cn } from "@/lib/utils";
import { type LucideIcon } from "lucide-react";

interface SidebarNavItemProps {
  icon: LucideIcon;
  label: string;
  href: string;
  isActive?: boolean;
}

export function SidebarNavItem({ icon: Icon, label, href, isActive }: SidebarNavItemProps) {
  return (
    <Link
      href={href}
      className={cn(
        "h-10 px-3 rounded-lg flex items-center gap-3 text-sm font-medium transition-colors",
        isActive
          ? "bg-mira-active-bg text-mira-active-text"
          : "text-gray-600 hover:bg-gray-100"
      )}
    >
      <Icon className="w-[18px] h-[18px] shrink-0" />
      <span>{label}</span>
    </Link>
  );
}
