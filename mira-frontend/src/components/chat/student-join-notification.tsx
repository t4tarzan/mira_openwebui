"use client";

interface StudentJoinNotificationProps {
  studentName: string;
}

export function StudentJoinNotification({ studentName }: StudentJoinNotificationProps) {
  return (
    <div className="flex justify-center my-2">
      <span className="bg-mira-notif-bg text-mira-notif-text rounded-full px-4 py-1.5 text-[13px] font-medium">
        {studentName} joined the chat!
      </span>
    </div>
  );
}
