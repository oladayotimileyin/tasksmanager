"use client";

import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { StatsCard } from "@/components/dashboard/StatsCard";
import { AIRecommendations } from "@/components/dashboard/AIRecommendations";
import { Progress } from "@/components/ui/progress";
import { mockProductivityStats, mockDailyPlan } from "@/lib/mock-data";
import {
  CheckSquare,
  Clock,
  Flame,
  Target,
  TrendingUp,
  TrendingDown,
  BarChart3,
} from "lucide-react";

export default function AnalyticsPage() {
  const stats = mockProductivityStats;

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-3xl font-bold">Analytics</h1>
        <p className="text-muted-foreground">
          View your productivity insights and trends.
        </p>
      </div>

      {/* Productivity Score */}
      <Card>
        <CardContent className="flex flex-col items-center justify-center p-8">
          <div className="relative flex h-32 w-32 items-center justify-center">
            <svg className="absolute h-full w-full -rotate-90" viewBox="0 0 36 36">
              <path
                className="text-muted"
                d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831"
                fill="none"
                stroke="currentColor"
                strokeWidth="3"
              />
              <path
                className="text-primary"
                d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831"
                fill="none"
                stroke="currentColor"
                strokeWidth="3"
                strokeDasharray={`${stats.productivity_score}, 100`}
              />
            </svg>
            <div className="text-center">
              <span className="text-3xl font-bold">{stats.productivity_score}</span>
              <span className="block text-xs text-muted-foreground">Score</span>
            </div>
          </div>
          <p className="mt-4 text-lg font-semibold">Productivity Score</p>
          <p className="text-sm text-muted-foreground">
            Great job! You&apos;re performing above average this week.
          </p>
        </CardContent>
      </Card>

      {/* Stats Grid */}
      <div className="grid gap-4 grid-cols-2 lg:grid-cols-4">
        <StatsCard
          title="Tasks Completed"
          value={stats.tasks_completed}
          icon={CheckSquare}
          trend={{ value: 15, isPositive: true }}
        />
        <StatsCard
          title="Focus Hours"
          value={`${Math.round(stats.focus_minutes / 60)}h`}
          icon={Clock}
          trend={{ value: 8, isPositive: true }}
        />
        <StatsCard
          title="Active Habits"
          value="5"
          icon={Flame}
        />
        <StatsCard
          title="Goals Progress"
          value="45%"
          icon={Target}
          trend={{ value: 3, isPositive: true }}
        />
      </div>

      <div className="grid gap-4 md:grid-cols-2">
        {/* Weekly Review */}
        <Card>
          <CardHeader>
            <CardTitle className="flex items-center gap-2 text-sm font-medium">
              <BarChart3 className="h-4 w-4" />
              Weekly Review
            </CardTitle>
          </CardHeader>
          <CardContent>
            <ul className="space-y-3">
              <li className="flex items-start gap-2 text-sm">
                <TrendingUp className="mt-0.5 h-4 w-4 shrink-0 text-green-500" />
                <span>Completed 12 tasks this week, up 15% from last week</span>
              </li>
              <li className="flex items-start gap-2 text-sm">
                <TrendingUp className="mt-0.5 h-4 w-4 shrink-0 text-green-500" />
                <span>Maintained meditation streak for 14 consecutive days</span>
              </li>
              <li className="flex items-start gap-2 text-sm">
                <TrendingDown className="mt-0.5 h-4 w-4 shrink-0 text-red-500" />
                <span>Reading habit missed 1 day this week</span>
              </li>
              <li className="flex items-start gap-2 text-sm">
                <TrendingUp className="mt-0.5 h-4 w-4 shrink-0 text-green-500" />
                <span>Focus time increased by 30 minutes daily average</span>
              </li>
            </ul>
          </CardContent>
        </Card>

        {/* AI Insights */}
        <AIRecommendations
          recommendations={[
            ...mockDailyPlan.recommendations,
            "Your peak productivity is between 9-11 AM. Schedule important tasks then.",
            "Consider breaking large tasks into smaller subtasks for better progress tracking.",
          ]}
        />
      </div>

      {/* Goals Progress */}
      <Card>
        <CardHeader>
          <CardTitle className="text-sm font-medium">Goals Progress</CardTitle>
        </CardHeader>
        <CardContent className="space-y-4">
          {[
            { name: "Run a half marathon", progress: 35, category: "Health" },
            { name: "Read 24 books", progress: 12, category: "Personal" },
            { name: "Get promoted to Senior", progress: 60, category: "Career" },
            { name: "Save $10,000", progress: 75, category: "Finance" },
          ].map((goal) => (
            <div key={goal.name} className="space-y-1">
              <div className="flex items-center justify-between text-sm">
                <span className="font-medium">{goal.name}</span>
                <span className="text-muted-foreground">{goal.progress}%</span>
              </div>
              <Progress value={goal.progress} />
            </div>
          ))}
        </CardContent>
      </Card>
    </div>
  );
}
