import { LanguageIndicator } from "@/components/shared/language-indicator";

export function HeroSection() {
  return (
    <div className="text-center w-full pt-8">
      <h1 className="text-xl md:text-[26px] font-semibold text-gray-900">
        Ready to learn? Ask anything!
      </h1>
      <div className="mt-2">
        <LanguageIndicator />
      </div>
    </div>
  );
}
