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
  user_id: string;
  title: string;
  description?: string;
  status: "todo" | "in_progress" | "done" | "cancelled";
  priority: "low" | "medium" | "high" | "urgent";
  due_date?: string;
  category?: string;
  project_id?: string;
  ai_generated: boolean;
  recurrence_rule?: string;
  created_at: string;
  updated_at: string;
}

export interface Project {
  id: string;
  user_id: string;
  name: string;
  description?: string;
  color: string;
  status: "active" | "archived" | "completed";
  created_at: string;
}

export interface Goal {
  id: string;
  user_id: string;
  title: string;
  description?: string;
  target_date?: string;
  progress: number;
  status: "active" | "completed" | "abandoned";
  category?: string;
  created_at: string;
}

export interface Habit {
  id: string;
  user_id: string;
  name: string;
  description?: string;
  frequency: "daily" | "weekly" | "monthly";
  streak_current: number;
  streak_best: number;
  color: string;
  created_at: string;
}

export interface HabitLog {
  id: string;
  habit_id: string;
  logged_at: string;
  notes?: string;
}

export interface CalendarEvent {
  id: string;
  user_id: string;
  title: string;
  description?: string;
  start_time: string;
  end_time: string;
  google_event_id?: string;
  is_synced: boolean;
  recurrence_rule?: string;
  created_at: string;
}

export interface Notification {
  id: string;
  user_id: string;
  type: string;
  title: string;
  message: string;
  read: boolean;
  channel: "push" | "email" | "in_app";
  scheduled_for?: string;
  sent_at?: string;
  created_at: string;
}

export interface AIConversation {
  id: string;
  user_id: string;
  messages: AIMessage[];
  context?: string;
  created_at: string;
}

export interface AIMessage {
  role: "user" | "assistant";
  content: string;
  timestamp: string;
}

export interface ProductivityAnalytics {
  id: string;
  user_id: string;
  date: string;
  tasks_completed: number;
  tasks_created: number;
  focus_minutes: number;
  productivity_score: number;
  created_at: string;
}
