import { Avatar, AvatarFallback, AvatarImage } from "@/components/ui/avatar";
import { cn } from "@/lib/utils";

interface User {
  id: string;
  name: string;
  imageUrl?: string;
}

interface AvatarStackProps {
  users: User[];
  max?: number;
  size?: "sm" | "md";
  showCount?: boolean;
  countLabel?: string;
  activeId?: string;
  className?: string;
}

const sizeClasses = {
  sm: "w-7 h-7 text-[10px]",
  md: "w-8 h-8 text-xs",
};

const colors = [
  "bg-rose-400",
  "bg-sky-400",
  "bg-emerald-400",
  "bg-amber-400",
  "bg-violet-400",
  "bg-pink-400",
];

export function AvatarStack({
  users,
  max = 3,
  size = "sm",
  showCount = true,
  countLabel = "learnt this topic",
  activeId,
  className,
}: AvatarStackProps) {
  const visible = users.slice(0, max);
  const remaining = users.length - max;

  return (
    <div className={cn("flex items-center", className)}>
      <div className="flex -space-x-2">
        {visible.map((user, i) => (
          <Avatar
            key={user.id}
            className={cn(
              sizeClasses[size],
              "ring-2 ring-white",
              activeId === user.id && "ring-green-400"
            )}
          >
            {user.imageUrl && <AvatarImage src={user.imageUrl} alt={user.name} />}
            <AvatarFallback
              className={cn(
                colors[i % colors.length],
                "text-white font-medium"
              )}
            >
              {user.name.charAt(0).toUpperCase()}
            </AvatarFallback>
          </Avatar>
        ))}
      </div>
      {showCount && users.length > 0 && (
        <span className="text-[13px] text-gray-500 ml-2">
          {remaining > 0 ? `+${remaining} ` : ""}
          {countLabel}
        </span>
      )}
    </div>
  );
}
