"use client";

import { useState, useEffect, useCallback } from "react";
import { Plus, ChevronDown } from "lucide-react";
import { Avatar, AvatarFallback, AvatarImage } from "@/components/ui/avatar";
import { Button } from "@/components/ui/button";
import {
  DropdownMenu,
  DropdownMenuContent,
  DropdownMenuItem,
  DropdownMenuTrigger,
} from "@/components/ui/dropdown-menu";
import { cn } from "@/lib/utils";
import { listStudents, createStudent, type StudentData } from "@/lib/api/client";

interface StudentSelectorProps {
  className?: string;
}

const FALLBACK_STUDENT = { id: "1", name: "Paridhi", avatar_url: undefined as string | undefined };

export function StudentSelector({ className }: StudentSelectorProps) {
  const [students, setStudents] = useState<{ id: string; name: string; avatar_url?: string }[]>([FALLBACK_STUDENT]);
  const [activeIdx, setActiveIdx] = useState(0);

  const refresh = useCallback(async () => {
    try {
      const data = await listStudents();
      if (data.length > 0) {
        setStudents(data.map((s: StudentData) => ({ id: s.id, name: s.name, avatar_url: s.avatar_url })));
      }
    } catch {
      // API not running
    }
  }, []);

  useEffect(() => { refresh(); }, [refresh]);

  const handleAdd = async () => {
    const name = window.prompt("Enter student name:");
    if (!name?.trim()) return;
    try {
      await createStudent(name.trim());
      await refresh();
    } catch {
      setStudents((prev) => [...prev, { id: `local-${Date.now()}`, name: name.trim() }]);
    }
    setActiveIdx(students.length);
  };

  const active = students[activeIdx] || students[0];

  return (
    <div className={cn("flex items-center gap-2 justify-end", className)}>
      <span className="text-[13px] text-gray-500">Student:</span>
      <DropdownMenu>
        <DropdownMenuTrigger asChild>
          <button className="flex items-center gap-1.5 cursor-pointer">
            <Avatar className="w-9 h-9 ring-2 ring-green-400">
              {active.avatar_url && <AvatarImage src={active.avatar_url} alt={active.name} />}
              <AvatarFallback className="bg-amber-400 text-white text-sm font-medium">
                {active.name.charAt(0).toUpperCase()}
              </AvatarFallback>
            </Avatar>
            {students.length > 1 && <ChevronDown className="w-3 h-3 text-gray-400" />}
          </button>
        </DropdownMenuTrigger>
        <DropdownMenuContent align="end">
          {students.map((s, i) => (
            <DropdownMenuItem key={s.id} onClick={() => setActiveIdx(i)}>
              {s.name}
            </DropdownMenuItem>
          ))}
        </DropdownMenuContent>
      </DropdownMenu>
      <Button variant="ghost" size="icon" className="w-7 h-7" onClick={handleAdd}>
        <Plus className="w-4 h-4 text-gray-400" />
      </Button>
    </div>
  );
}
