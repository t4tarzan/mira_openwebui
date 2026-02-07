"use client";

import { Avatar, AvatarFallback, AvatarImage } from "@/components/ui/avatar";
import { Separator } from "@/components/ui/separator";

interface SidebarUserProfileProps {
  name: string;
  email: string;
  imageUrl?: string;
}

export function SidebarUserProfile({ name, email, imageUrl }: SidebarUserProfileProps) {
  return (
    <div>
      <Separator className="bg-gray-100" />
      <div className="flex items-center gap-3 px-4 py-3">
        <Avatar className="w-9 h-9">
          {imageUrl && <AvatarImage src={imageUrl} alt={name} />}
          <AvatarFallback className="bg-amber-400 text-white text-sm font-medium">
            {name.charAt(0).toUpperCase()}
          </AvatarFallback>
        </Avatar>
        <div className="min-w-0 flex-1">
          <p className="text-sm font-semibold text-gray-900 truncate">{name}</p>
          <p className="text-xs text-gray-500 truncate">{email}</p>
        </div>
      </div>
    </div>
  );
}
