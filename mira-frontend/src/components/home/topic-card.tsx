"use client";

import { Check } from "lucide-react";
import { Card, CardContent } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { AvatarStack } from "@/components/shared/avatar-stack";

interface TopicCardProps {
  question: string;
  learnerCount: number;
  learners?: { id: string; name: string; imageUrl?: string }[];
  onLearn?: () => void;
  onQuiz?: () => void;
}

const DEMO_LEARNERS = [
  { id: "1", name: "Ava" },
  { id: "2", name: "Ben" },
  { id: "3", name: "Cara" },
];

export function TopicCard({
  question,
  learnerCount,
  learners = DEMO_LEARNERS,
  onLearn,
  onQuiz,
}: TopicCardProps) {
  return (
    <Card className="rounded-2xl border border-gray-200 shadow-sm overflow-hidden">
      <CardContent className="px-7 pt-7 pb-0">
        <p className="text-[16px] font-medium text-gray-800 leading-snug">{question}</p>

        <AvatarStack
          users={learners}
          max={3}
          showCount
          countLabel={`+${Math.max(0, learnerCount - 3)} learnt this topic`}
          className="mt-4 mb-5"
        />
      </CardContent>
      <div className="flex">
        <button
          className="flex-1 py-3.5 text-[14px] font-medium text-gray-500 bg-gray-50 hover:bg-gray-100 transition-colors"
          onClick={onLearn}
        >
          Learn this topic
        </button>
        <button
          className="flex-1 py-3.5 text-[14px] font-medium text-green-600 bg-green-50 hover:bg-green-100 transition-colors flex items-center justify-center gap-1.5"
          onClick={onQuiz}
        >
          <Check className="w-4 h-4" />
          Yes, Take a quiz!
        </button>
      </div>
    </Card>
  );
}
