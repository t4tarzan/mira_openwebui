"use client";

import { AvatarStack } from "@/components/shared/avatar-stack";

interface MultiStudentBarProps {
  students: { id: string; name: string; imageUrl?: string }[];
  activeId?: string;
}

export function MultiStudentBar({ students, activeId }: MultiStudentBarProps) {
  return (
    <div className="flex items-center gap-2 justify-end px-4 py-2">
      <span className="text-[13px] text-gray-500">Student:</span>
      <AvatarStack users={students} max={5} size="md" showCount={false} activeId={activeId} />
    </div>
  );
}
