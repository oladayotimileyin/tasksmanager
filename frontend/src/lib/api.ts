import type {
  Task,
  Project,
  Goal,
  Habit,
  CalendarEvent,
  Notification,
  DailyPlan,
  WeeklyPlan,
  ProductivityStats,
  AIMessage,
} from "@/types";

const API_BASE = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000/api/v1";

class APIClient {
  private baseUrl: string;
  private token: string | null = null;

  constructor() {
    this.baseUrl = API_BASE;
  }

  setToken(token: string) {
    this.token = token;
  }

  private async request<T>(
    endpoint: string,
    options: RequestInit = {}
  ): Promise<T> {
    const headers: Record<string, string> = {
      "Content-Type": "application/json",
    };

    if (this.token) {
      headers["Authorization"] = `Bearer ${this.token}`;
    }

    const response = await fetch(`${this.baseUrl}${endpoint}`, {
      ...options,
      headers: {
        ...headers,
        ...options.headers,
      },
    });

    if (!response.ok) {
      throw new Error(`API Error: ${response.status} ${response.statusText}`);
    }

    if (response.status === 204) {
      return undefined as T;
    }

    return response.json();
  }

  // Tasks
  async getTasks(filters?: {
    status?: string;
    priority?: string;
    project_id?: string;
    search?: string;
  }): Promise<Task[]> {
    const params = new URLSearchParams();
    if (filters) {
      Object.entries(filters).forEach(([key, value]) => {
        if (value) params.append(key, value);
      });
    }
    const query = params.toString() ? `?${params.toString()}` : "";
    return this.request<Task[]>(`/tasks${query}`);
  }

  async createTask(data: Partial<Task>): Promise<Task> {
    return this.request<Task>("/tasks", {
      method: "POST",
      body: JSON.stringify(data),
    });
  }

  async createTaskFromAI(text: string): Promise<Task> {
    return this.request<Task>("/tasks/ai", {
      method: "POST",
      body: JSON.stringify({ text }),
    });
  }

  async updateTask(id: string, data: Partial<Task>): Promise<Task> {
    return this.request<Task>(`/tasks/${id}`, {
      method: "PUT",
      body: JSON.stringify(data),
    });
  }

  async deleteTask(id: string): Promise<void> {
    return this.request<void>(`/tasks/${id}`, { method: "DELETE" });
  }

  async getTodayTasks(): Promise<Task[]> {
    return this.request<Task[]>("/tasks/today");
  }

  async prioritizeTasks(): Promise<Task[]> {
    return this.request<Task[]>("/tasks/prioritize");
  }

  // Projects
  async getProjects(): Promise<Project[]> {
    return this.request<Project[]>("/projects");
  }

  async createProject(data: Partial<Project>): Promise<Project> {
    return this.request<Project>("/projects", {
      method: "POST",
      body: JSON.stringify(data),
    });
  }

  // Goals
  async getGoals(): Promise<Goal[]> {
    return this.request<Goal[]>("/goals");
  }

  async createGoal(data: Partial<Goal>): Promise<Goal> {
    return this.request<Goal>("/goals", {
      method: "POST",
      body: JSON.stringify(data),
    });
  }

  async updateGoalProgress(id: string, progress: number): Promise<Goal> {
    return this.request<Goal>(`/goals/${id}`, {
      method: "PUT",
      body: JSON.stringify({ progress }),
    });
  }

  // Habits
  async getHabits(): Promise<Habit[]> {
    return this.request<Habit[]>("/habits");
  }

  async createHabit(data: Partial<Habit>): Promise<Habit> {
    return this.request<Habit>("/habits", {
      method: "POST",
      body: JSON.stringify(data),
    });
  }

  async logHabit(id: string): Promise<void> {
    return this.request<void>(`/habits/${id}/log`, { method: "POST" });
  }

  async getStreaks(): Promise<Record<string, { current: number; best: number }>> {
    return this.request<Record<string, { current: number; best: number }>>("/habits/streaks");
  }

  // Calendar
  async getEvents(start?: string, end?: string): Promise<CalendarEvent[]> {
    const params = new URLSearchParams();
    if (start) params.append("start", start);
    if (end) params.append("end", end);
    const query = params.toString() ? `?${params.toString()}` : "";
    return this.request<CalendarEvent[]>(`/calendar/events${query}`);
  }

  async createEvent(data: Partial<CalendarEvent>): Promise<CalendarEvent> {
    return this.request<CalendarEvent>("/calendar/events", {
      method: "POST",
      body: JSON.stringify(data),
    });
  }

  async getAuthUrl(): Promise<string> {
    return this.request<string>("/calendar/auth-url");
  }

  async syncCalendar(): Promise<void> {
    return this.request<void>("/calendar/sync", { method: "POST" });
  }

  // AI
  async parseText(text: string): Promise<Partial<Task>> {
    return this.request<Partial<Task>>("/ai/parse", {
      method: "POST",
      body: JSON.stringify({ text }),
    });
  }

  async chat(messages: AIMessage[]): Promise<string> {
    const response = await this.request<{ response: string }>("/ai/chat", {
      method: "POST",
      body: JSON.stringify({ messages }),
    });
    return response.response;
  }

  async getDailyPlan(): Promise<DailyPlan> {
    return this.request<DailyPlan>("/ai/daily-plan", { method: "POST" });
  }

  async getWeeklyPlan(): Promise<WeeklyPlan> {
    return this.request<WeeklyPlan>("/ai/weekly-plan", { method: "POST" });
  }

  async getRecommendations(): Promise<string[]> {
    const response = await this.request<{ recommendations: string[] }>("/ai/recommendations");
    return response.recommendations;
  }

  // Voice
  async processVoice(transcript: string): Promise<{ action: string; data: unknown }> {
    return this.request<{ action: string; data: unknown }>("/voice/process", {
      method: "POST",
      body: JSON.stringify({ transcript }),
    });
  }

  // Analytics
  async getDailyStats(): Promise<ProductivityStats> {
    return this.request<ProductivityStats>("/analytics/daily");
  }

  async getWeeklyStats(): Promise<ProductivityStats> {
    return this.request<ProductivityStats>("/analytics/weekly");
  }

  async getProductivityScore(): Promise<number> {
    const response = await this.request<{ score: number }>("/analytics/score");
    return response.score;
  }

  async getTrends(days?: number): Promise<ProductivityStats[]> {
    const query = days ? `?days=${days}` : "";
    return this.request<ProductivityStats[]>(`/analytics/trends${query}`);
  }

  // Notifications
  async getNotifications(unreadOnly?: boolean): Promise<Notification[]> {
    const query = unreadOnly ? "?unread_only=true" : "";
    return this.request<Notification[]>(`/notifications${query}`);
  }

  async markRead(id: string): Promise<void> {
    return this.request<void>(`/notifications/${id}/read`, { method: "PUT" });
  }

  async markAllRead(): Promise<void> {
    return this.request<void>("/notifications/read-all", { method: "PUT" });
  }
}

export const api = new APIClient();
