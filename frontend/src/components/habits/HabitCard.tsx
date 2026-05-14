"use client";

import { Card, CardContent } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Badge } from "@/components/ui/badge";
import { StreakCounter } from "./StreakCounter";
import type { Habit } from "@/types";
import { Check } from "lucide-react";

interface HabitCardProps {
  habit: Habit;
  onLog?: (habit: Habit) => void;
}

function isLoggedToday(lastLogged?: string): boolean {
  if (!lastLogged) return false;
  const today = new Date().toDateString();
  return new Date(lastLogged).toDateString() === today;
}

export function HabitCard({ habit, onLog }: HabitCardProps) {
  const loggedToday = isLoggedToday(habit.last_logged);

  return (
    <Card>
      <CardContent className="p-4">
        <div className="flex items-start justify-between">
          <div className="space-y-1">
            <div className="flex items-center gap-2">
              <div
                className="h-3 w-3 rounded-full"
                style={{ backgroundColor: habit.color }}
              />
              <h3 className="font-medium">{habit.name}</h3>
            </div>
            {habit.description && (
              <p className="text-xs text-muted-foreground">{habit.description}</p>
            )}
            <div className="flex items-center gap-2">
              <Badge variant="outline" className="text-xs">
                {habit.frequency}
              </Badge>
              <StreakCounter current={habit.streak_current} best={habit.streak_best} />
            </div>
          </div>
          <Button
            variant={loggedToday ? "secondary" : "default"}
            size="sm"
            onClick={() => onLog?.(habit)}
            disabled={loggedToday}
          >
            {loggedToday ? (
              <>
                <Check className="mr-1 h-3 w-3" />
                Done
              </>
            ) : (
              "Log"
            )}
          </Button>
        </div>
      </CardContent>
    </Card>
  );
}
