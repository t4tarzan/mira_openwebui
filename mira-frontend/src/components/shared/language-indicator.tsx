import { cn } from "@/lib/utils";

interface LanguageIndicatorProps {
  languages?: string[];
  onClick?: () => void;
  className?: string;
}

const DEFAULT_LANGUAGES = ["English", "हिंदी", "தமிழ்"];

export function LanguageIndicator({
  languages = DEFAULT_LANGUAGES,
  onClick,
  className,
}: LanguageIndicatorProps) {
  return (
    <span
      className={cn(
        "text-sm text-gray-500 select-none",
        onClick && "hover:text-gray-700 cursor-pointer",
        className
      )}
      onClick={onClick}
    >
      {languages.join(" · ")}
    </span>
  );
}
