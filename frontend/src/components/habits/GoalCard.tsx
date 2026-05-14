import { Card, CardContent } from "@/components/ui/card";
import { Progress } from "@/components/ui/progress";
import { Badge } from "@/components/ui/badge";
import type { Goal } from "@/types";
import { Target } from "lucide-react";

interface GoalCardProps {
  goal: Goal;
}

export function GoalCard({ goal }: GoalCardProps) {
  const targetDate = goal.target_date ? new Date(goal.target_date) : null;

  return (
    <Card>
      <CardContent className="p-4 space-y-3">
        <div className="flex items-start justify-between">
          <div className="flex items-center gap-2">
            <Target className="h-4 w-4 text-primary" />
            <h3 className="font-medium text-sm">{goal.title}</h3>
          </div>
          <Badge
            variant={goal.status === "active" ? "default" : "secondary"}
            className="text-xs"
          >
            {goal.status}
          </Badge>
        </div>
        {goal.description && (
          <p className="text-xs text-muted-foreground">{goal.description}</p>
        )}
        <div className="space-y-1">
          <div className="flex justify-between text-xs">
            <span className="text-muted-foreground">Progress</span>
            <span className="font-medium">{goal.progress}%</span>
          </div>
          <Progress value={goal.progress} />
        </div>
        {targetDate && (
          <p className="text-xs text-muted-foreground">
            Target: {targetDate.toLocaleDateString()}
          </p>
        )}
        <Badge variant="outline" className="text-xs">
          {goal.category}
        </Badge>
      </CardContent>
    </Card>
  );
}
