"use client";

import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { TaskCard } from "./TaskCard";
import type { Task } from "@/types";

interface EisenhowerMatrixProps {
  tasks: Task[];
  onToggleStatus?: (task: Task) => void;
}

const quadrants = [
  { key: "do_first" as const, title: "Do First", subtitle: "Urgent & Important", color: "border-red-500" },
  { key: "schedule" as const, title: "Schedule", subtitle: "Not Urgent & Important", color: "border-blue-500" },
  { key: "delegate" as const, title: "Delegate", subtitle: "Urgent & Not Important", color: "border-yellow-500" },
  { key: "eliminate" as const, title: "Eliminate", subtitle: "Not Urgent & Not Important", color: "border-gray-500" },
];

export function EisenhowerMatrix({ tasks, onToggleStatus }: EisenhowerMatrixProps) {
  return (
    <div className="grid grid-cols-1 gap-4 md:grid-cols-2">
      {quadrants.map((quadrant) => {
        const quadrantTasks = tasks.filter((t) => t.quadrant === quadrant.key);
        return (
          <Card key={quadrant.key} className={`border-t-4 ${quadrant.color}`}>
            <CardHeader className="pb-2">
              <CardTitle className="text-sm font-semibold">{quadrant.title}</CardTitle>
              <p className="text-xs text-muted-foreground">{quadrant.subtitle}</p>
            </CardHeader>
            <CardContent className="space-y-2">
              {quadrantTasks.length === 0 ? (
                <p className="py-4 text-center text-xs text-muted-foreground">
                  No tasks
                </p>
              ) : (
                quadrantTasks.map((task) => (
                  <TaskCard key={task.id} task={task} onToggleStatus={onToggleStatus} />
                ))
              )}
            </CardContent>
          </Card>
        );
      })}
    </div>
  );
}
