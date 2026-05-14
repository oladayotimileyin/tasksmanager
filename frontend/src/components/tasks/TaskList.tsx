"use client";

import { TaskCard } from "./TaskCard";
import type { Task } from "@/types";
import { ClipboardList } from "lucide-react";

interface TaskListProps {
  tasks: Task[];
  onToggleStatus?: (task: Task) => void;
}

export function TaskList({ tasks, onToggleStatus }: TaskListProps) {
  if (tasks.length === 0) {
    return (
      <div className="flex flex-col items-center justify-center py-12 text-center">
        <ClipboardList className="h-12 w-12 text-muted-foreground/50" />
        <p className="mt-4 text-sm text-muted-foreground">No tasks found</p>
        <p className="text-xs text-muted-foreground">
          Create a new task to get started
        </p>
      </div>
    );
  }

  return (
    <div className="space-y-2">
      {tasks.map((task) => (
        <TaskCard key={task.id} task={task} onToggleStatus={onToggleStatus} />
      ))}
    </div>
  );
}
