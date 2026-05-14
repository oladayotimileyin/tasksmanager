export interface User {
  id: string;
  email: string;
  name: string;
  avatar_url?: string;
  google_calendar_connected: boolean;
  created_at: string;
  updated_at: string;
}

export interface Task {
  id: string;
  title: string;
  description?: string;
  status: "pending" | "in_progress" | "completed" | "cancelled";
  priority: "low" | "medium" | "high" | "urgent";
  due_date?: string;
  category?: string;
  project_id?: string;
  ai_generated: boolean;
  recurrence_rule?: string;
  quadrant?: "do_first" | "schedule" | "delegate" | "eliminate";
  created_at: string;
  updated_at: string;
}

export interface Project {
  id: string;
  name: string;
  description?: string;
  color: string;
  status: "active" | "completed" | "archived";
  task_count: number;
  completed_count: number;
  created_at: string;
}

export interface Goal {
  id: string;
  title: string;
  description?: string;
  target_date?: string;
  progress: number;
  status: "active" | "completed" | "abandoned";
  category: string;
  created_at: string;
}

export interface Habit {
  id: string;
  name: string;
  description?: string;
  frequency: "daily" | "weekly" | "custom";
  streak_current: number;
  streak_best: number;
  color: string;
  last_logged?: string;
  created_at: string;
}

export interface CalendarEvent {
  id: string;
  title: string;
  description?: string;
  start_time: string;
  end_time: string;
  is_synced: boolean;
  created_at: string;
}

export interface Notification {
  id: string;
  type: "reminder" | "ai_suggestion" | "system";
  title: string;
  message: string;
  read: boolean;
  created_at: string;
}

export interface DailyPlan {
  date: string;
  time_blocks: TimeBlock[];
  focus_blocks: TimeBlock[];
  breaks: TimeBlock[];
  recommendations: string[];
}

export interface TimeBlock {
  start: string;
  end: string;
  title: string;
  type: "task" | "event" | "focus" | "break";
}

export interface WeeklyPlan {
  week_start: string;
  days: DailyPlan[];
  weekly_goals: string[];
  review_prompts: string[];
}

export interface ProductivityStats {
  tasks_completed: number;
  tasks_created: number;
  focus_minutes: number;
  productivity_score: number;
  streak_days: number;
}

export interface AIMessage {
  role: "user" | "assistant";
  content: string;
  timestamp: string;
}
