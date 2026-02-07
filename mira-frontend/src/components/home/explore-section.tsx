"use client";

import { GradeSelector } from "./grade-selector";
import { SubjectPills } from "./subject-pills";
import { TopicCard } from "./topic-card";

const DEMO_TOPICS = [
  {
    id: "1",
    question: "Do you know why is carbon able to form a large number of compounds?",
    learnerCount: 10,
  },
  {
    id: "2",
    question: "Do you know the three factors responsible for the distribution of population in India?",
    learnerCount: 15,
  },
  {
    id: "3",
    question: "What is the difference between biodegradable and non-biodegradable waste?",
    learnerCount: 8,
  },
];

interface ExploreSectionProps {
  onLearn?: (question: string) => void;
  onQuiz?: (question: string) => void;
}

export function ExploreSection({ onLearn, onQuiz }: ExploreSectionProps) {
  return (
    <div className="max-w-2xl mt-12 w-full">
      {/* Header row */}
      <div className="flex items-center justify-between mb-4">
        <h2 className="text-lg font-semibold text-gray-900">Explore</h2>
        <GradeSelector />
      </div>

      {/* Subject pills */}
      <SubjectPills className="mb-6" />

      {/* Topic cards */}
      <div className="flex flex-col gap-4">
        {DEMO_TOPICS.map((topic) => (
          <TopicCard
            key={topic.id}
            question={topic.question}
            learnerCount={topic.learnerCount}
            onLearn={() => onLearn?.(topic.question)}
            onQuiz={() => onQuiz?.(topic.question)}
          />
        ))}
      </div>
    </div>
  );
}
