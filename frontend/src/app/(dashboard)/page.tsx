"use client";

import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { StatsCard } from "@/components/dashboard/StatsCard";
import { QuickAddTask } from "@/components/dashboard/QuickAddTask";
import { AIRecommendations } from "@/components/dashboard/AIRecommendations";
import { UpcomingDeadlines } from "@/components/dashboard/UpcomingDeadlines";
import { TaskList } from "@/components/tasks/TaskList";
import { EventCard } from "@/components/calendar/EventCard";
import { StreakCounter } from "@/components/habits/StreakCounter";
import {
  mockTasks,
  mockCalendarEvents,
  mockHabits,
  mockProductivityStats,
  mockDailyPlan,
} from "@/lib/mock-data";
import {
  CheckSquare,
  Target,
  Zap,
  Flame,
  Calendar,
} from "lucide-react";

export default function DashboardPage() {
  const todayTasks = mockTasks.filter(
    (t) => t.status !== "completed" && t.status !== "cancelled"
  );
  const completedToday = mockTasks.filter((t) => t.status === "completed").length;
  const todayEvents = mockCalendarEvents.slice(0, 3);

  return (
    <div className="space-y-6">
      {/* Welcome */}
      <div>
        <h1 className="text-3xl font-bold">Good morning! 👋</h1>
        <p className="text-muted-foreground">
          {new Date().toLocaleDateString("en-US", {
            weekday: "long",
            month: "long",
            day: "numeric",
            year: "numeric",
          })}
        </p>
      </div>

      {/* Quick Add */}
      <QuickAddTask />

      {/* Stats Row */}
      <div className="grid gap-4 grid-cols-2 lg:grid-cols-4">
        <StatsCard
          title="Tasks Today"
          value={todayTasks.length}
          icon={CheckSquare}
          trend={{ value: 12, isPositive: true }}
        />
        <StatsCard
          title="Completed"
          value={completedToday}
          icon={Target}
        />
        <StatsCard
          title="Productivity"
          value={`${mockProductivityStats.productivity_score}%`}
          icon={Zap}
          trend={{ value: 5, isPositive: true }}
        />
        <StatsCard
          title="Streak"
          value={`${mockProductivityStats.streak_days} days`}
          icon={Flame}
        />
      </div>

      {/* Main Grid */}
      <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-3">
        {/* Today's Tasks */}
        <Card className="md:col-span-1 lg:col-span-2">
          <CardHeader className="pb-3">
            <CardTitle className="text-sm font-medium">Today&apos;s Tasks</CardTitle>
          </CardHeader>
          <CardContent>
            <TaskList tasks={todayTasks.slice(0, 5)} />
          </CardContent>
        </Card>

        {/* Calendar Overview */}
        <Card>
          <CardHeader className="pb-3">
            <CardTitle className="flex items-center gap-2 text-sm font-medium">
              <Calendar className="h-4 w-4 text-blue-500" />
              Upcoming Events
            </CardTitle>
          </CardHeader>
          <CardContent className="space-y-2">
            {todayEvents.map((event) => (
              <EventCard key={event.id} event={event} />
            ))}
          </CardContent>
        </Card>

        {/* Upcoming Deadlines */}
        <UpcomingDeadlines tasks={mockTasks} />

        {/* AI Recommendations */}
        <AIRecommendations recommendations={mockDailyPlan.recommendations} />

        {/* Habit Streaks */}
        <Card>
          <CardHeader className="pb-3">
            <CardTitle className="flex items-center gap-2 text-sm font-medium">
              <Flame className="h-4 w-4 text-orange-500" />
              Habit Streaks
            </CardTitle>
          </CardHeader>
          <CardContent>
            <div className="space-y-3">
              {mockHabits.slice(0, 4).map((habit) => (
                <div key={habit.id} className="flex items-center justify-between">
                  <div className="flex items-center gap-2">
                    <div
                      className="h-2.5 w-2.5 rounded-full"
                      style={{ backgroundColor: habit.color }}
                    />
                    <span className="text-sm">{habit.name}</span>
                  </div>
                  <StreakCounter
                    current={habit.streak_current}
                    best={habit.streak_best}
                  />
                </div>
              ))}
            </div>
          </CardContent>
        </Card>
      </div>
    </div>
  );
}
