"use client";

import { Card, CardContent } from "@/components/ui/card";
import { TaskPriorityBadge } from "./TaskPriorityBadge";
import { Badge } from "@/components/ui/badge";
import type { Task } from "@/types";
import { Calendar, CheckCircle2, Circle } from "lucide-react";
import { cn } from "@/lib/utils";

interface TaskCardProps {
  task: Task;
  onToggleStatus?: (task: Task) => void;
}

export function TaskCard({ task, onToggleStatus }: TaskCardProps) {
  const isCompleted = task.status === "completed";
  const dueDate = task.due_date ? new Date(task.due_date) : null;
  const isOverdue = dueDate && dueDate < new Date() && !isCompleted;

  return (
    <Card className={cn("transition-all hover:shadow-md", isCompleted && "opacity-60")}>
      <CardContent className="flex items-start gap-3 p-4">
        <button
          onClick={() => onToggleStatus?.(task)}
          className="mt-0.5 shrink-0 text-muted-foreground hover:text-primary"
        >
          {isCompleted ? (
            <CheckCircle2 className="h-5 w-5 text-green-500" />
          ) : (
            <Circle className="h-5 w-5" />
          )}
        </button>
        <div className="min-w-0 flex-1 space-y-1">
          <p className={cn("text-sm font-medium leading-tight", isCompleted && "line-through")}>
            {task.title}
          </p>
          <div className="flex flex-wrap items-center gap-2">
            <TaskPriorityBadge priority={task.priority} />
            {task.category && (
              <Badge variant="outline" className="text-xs">
                {task.category}
              </Badge>
            )}
            {dueDate && (
              <span
                className={cn(
                  "flex items-center gap-1 text-xs text-muted-foreground",
                  isOverdue && "text-red-500"
                )}
              >
                <Calendar className="h-3 w-3" />
                {dueDate.toLocaleDateString()}
              </span>
            )}
            {task.ai_generated && (
              <Badge variant="secondary" className="text-xs">
                AI
              </Badge>
            )}
          </div>
        </div>
      </CardContent>
    </Card>
  );
}
