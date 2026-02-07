"use client";

import { Avatar, AvatarFallback, AvatarImage } from "@/components/ui/avatar";
import { Badge } from "@/components/ui/badge";

interface UserMessageBubbleProps {
  text: string;
  originalText?: string;
  sourceLanguage?: string;
  sourceLanguageName?: string;
  studentName?: string;
  studentImage?: string;
}

export function UserMessageBubble({
  text,
  originalText,
  sourceLanguage,
  sourceLanguageName,
  studentName = "Student",
  studentImage,
}: UserMessageBubbleProps) {
  const showBilingual = originalText && sourceLanguage && sourceLanguage !== "english" && originalText !== text;

  return (
    <div className="flex flex-col items-end mb-6">
      <div className="bg-gray-100 rounded-2xl px-5 py-3 max-w-[80%]">
        {showBilingual && (
          <div className="mb-2 pb-2 border-b border-gray-200">
            <div className="flex items-center gap-1.5 mb-1">
              <Badge variant="secondary" className="text-[10px] px-1.5 py-0 bg-indigo-100 text-indigo-600">
                {sourceLanguageName || sourceLanguage}
              </Badge>
            </div>
            <p className="text-[14px] text-gray-500">{originalText}</p>
          </div>
        )}
        <p className="text-[15px] text-gray-900">{text}</p>
      </div>
      <div className="flex items-center gap-2 mt-2">
        <span className="text-[13px] text-gray-500">Student:</span>
        <Avatar className="w-7 h-7">
          {studentImage && <AvatarImage src={studentImage} alt={studentName} />}
          <AvatarFallback className="bg-amber-400 text-white text-[10px] font-medium">
            {studentName.charAt(0).toUpperCase()}
          </AvatarFallback>
        </Avatar>
      </div>
    </div>
  );
}
