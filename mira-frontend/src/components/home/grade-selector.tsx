"use client";

import { useState } from "react";
import {
  DropdownMenu,
  DropdownMenuContent,
  DropdownMenuItem,
  DropdownMenuTrigger,
} from "@/components/ui/dropdown-menu";
import { ChevronDown } from "lucide-react";

const GRADES = [
  "CBSE | Class 10",
  "CBSE | Class 9",
  "CBSE | Class 8",
  "ICSE | Class 10",
  "ICSE | Class 9",
];

interface GradeSelectorProps {
  value?: string;
  onChange?: (value: string) => void;
}

export function GradeSelector({ value, onChange }: GradeSelectorProps) {
  const [selected, setSelected] = useState(value || GRADES[0]);

  const handleSelect = (grade: string) => {
    setSelected(grade);
    onChange?.(grade);
  };

  return (
    <DropdownMenu>
      <DropdownMenuTrigger asChild>
        <button className="flex items-center gap-1 text-sm text-gray-600 hover:text-gray-900 transition-colors">
          {selected}
          <ChevronDown className="w-4 h-4" />
        </button>
      </DropdownMenuTrigger>
      <DropdownMenuContent align="end">
        {GRADES.map((grade) => (
          <DropdownMenuItem key={grade} onClick={() => handleSelect(grade)}>
            {grade}
          </DropdownMenuItem>
        ))}
      </DropdownMenuContent>
    </DropdownMenu>
  );
}
