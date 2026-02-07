"use client";

import { useState } from "react";
import { FlaskConical, Grid3X3, Type, Globe, Languages } from "lucide-react";
import { cn } from "@/lib/utils";
import { type LucideIcon } from "lucide-react";

interface Subject {
  name: string;
  color: string;
  borderColor: string;
  bgColor: string;
  tintBg: string;
  icon: LucideIcon | null;
}

const SUBJECTS: Subject[] = [
  { name: "All Subjects", color: "text-gray-700", borderColor: "border-gray-300", bgColor: "bg-gray-700", tintBg: "bg-gray-50", icon: null },
  { name: "Science", color: "text-red-500", borderColor: "border-red-200", bgColor: "bg-red-500", tintBg: "bg-red-50", icon: FlaskConical },
  { name: "Math", color: "text-indigo-500", borderColor: "border-indigo-200", bgColor: "bg-indigo-500", tintBg: "bg-indigo-50", icon: Grid3X3 },
  { name: "English", color: "text-teal-500", borderColor: "border-teal-200", bgColor: "bg-teal-500", tintBg: "bg-teal-50", icon: Type },
  { name: "Social", color: "text-green-500", borderColor: "border-green-200", bgColor: "bg-green-500", tintBg: "bg-green-50", icon: Globe },
  { name: "Hindi", color: "text-violet-500", borderColor: "border-violet-200", bgColor: "bg-violet-500", tintBg: "bg-violet-50", icon: Languages },
];

interface SubjectPillsProps {
  onSelect?: (subject: string) => void;
  className?: string;
}

export function SubjectPills({ onSelect, className }: SubjectPillsProps) {
  const [active, setActive] = useState("All Subjects");

  const handleClick = (name: string) => {
    setActive(name);
    onSelect?.(name);
  };

  return (
    <div className={cn("flex items-center gap-2.5 flex-wrap", className)}>
      {/* Desktop: thin-border pills in a single row */}
      {SUBJECTS.map((subject) => {
        const isActive = active === subject.name;
        const Icon = subject.icon;

        return (
          <button
            key={subject.name}
            onClick={() => handleClick(subject.name)}
            className={cn(
              "rounded-full border flex items-center gap-1.5 text-[13px] font-medium transition-all",
              "hidden md:flex px-3.5 py-1.5",
              isActive
                ? cn(subject.bgColor, "text-white border-transparent")
                : cn(subject.tintBg, subject.color, subject.borderColor)
            )}
          >
            {Icon && <Icon className="w-3.5 h-3.5" />}
            <span>{subject.name}</span>
          </button>
        );
      })}

      {/* Mobile: icon-only circles */}
      <div className="flex md:hidden items-center gap-2">
        <button
          onClick={() => handleClick("All Subjects")}
          className={cn(
            "flex items-center gap-1 text-xs font-medium px-3 py-1.5 rounded-full border",
            active === "All Subjects"
              ? "bg-gray-700 text-white border-gray-700"
              : "text-gray-700 border-gray-300"
          )}
        >
          All Subjects
          <svg className="w-3 h-3" viewBox="0 0 12 12" fill="currentColor">
            <path d="M3 5l3 3 3-3" />
          </svg>
        </button>
        {SUBJECTS.filter((s) => s.icon).map((subject) => {
          const Icon = subject.icon!;
          const isActive = active === subject.name;
          return (
            <button
              key={subject.name}
              onClick={() => handleClick(subject.name)}
              className={cn(
                "w-8 h-8 rounded-full flex items-center justify-center transition-all",
                isActive
                  ? cn(subject.bgColor, "text-white ring-2 ring-offset-1", subject.borderColor.replace("border", "ring"))
                  : cn(subject.bgColor, "text-white opacity-70")
              )}
            >
              <Icon className="w-4 h-4" />
            </button>
          );
        })}
      </div>
    </div>
  );
}
