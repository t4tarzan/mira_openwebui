"use client";

import { ExploreSection } from "@/components/home/explore-section";

export default function TopicsPage() {
  return (
    <div className="flex flex-col items-center px-4 pb-12">
      <div className="max-w-2xl mx-auto w-full pt-8">
        <h1 className="text-xl font-semibold text-gray-900 mb-6">All Topics</h1>
      </div>
      <ExploreSection />
    </div>
  );
}
