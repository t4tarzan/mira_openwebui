import { Avatar, AvatarFallback, AvatarImage } from "@/components/ui/avatar";
import { cn } from "@/lib/utils";

interface FloatingUserAvatarProps {
  name?: string;
  imageUrl?: string;
  className?: string;
}

export function FloatingUserAvatar({
  name = "P",
  imageUrl,
  className,
}: FloatingUserAvatarProps) {
  return (
    <div
      className={cn(
        "fixed right-6 top-1/3 z-50 hidden md:flex",
        className
      )}
    >
      <Avatar className="w-10 h-10 shadow-md">
        {imageUrl && <AvatarImage src={imageUrl} alt={name} />}
        <AvatarFallback className="bg-mira-user text-white font-semibold text-sm">
          {name.charAt(0).toUpperCase()}
        </AvatarFallback>
      </Avatar>
    </div>
  );
}
