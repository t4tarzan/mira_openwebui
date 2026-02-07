import { cn } from "@/lib/utils";

interface MiraLogoProps {
  showText?: boolean;
  size?: "sm" | "md" | "lg";
  className?: string;
}

const sizeMap = {
  sm: "w-7 h-7",
  md: "w-8 h-8",
  lg: "w-10 h-10",
};

const iconSizeMap = {
  sm: 14,
  md: 16,
  lg: 20,
};

export function MiraLogo({ showText = true, size = "md", className }: MiraLogoProps) {
  return (
    <div className={cn("flex items-center gap-2", className)}>
      <div
        className={cn(
          "rounded-full bg-mira-navy flex items-center justify-center shrink-0",
          sizeMap[size]
        )}
      >
        <svg
          width={iconSizeMap[size]}
          height={iconSizeMap[size]}
          viewBox="0 0 24 24"
          fill="none"
          stroke="white"
          strokeWidth="2.5"
          strokeLinecap="round"
          strokeLinejoin="round"
        >
          <path d="M12 12c-2-2.67-6-2.67-6 0s4 2.67 6 0 6-2.67 6 0-4 2.67-6 0" />
        </svg>
      </div>
      {showText && (
        <span className="font-bold text-mira-navy text-base tracking-tight">
          MIRA
        </span>
      )}
    </div>
  );
}
