"use client";

import { useState, useRef, useEffect } from "react";
import { Card } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { ScrollArea } from "@/components/ui/scroll-area";
import { VoiceInputButton } from "@/components/voice/VoiceInputButton";
import { mockAIMessages } from "@/lib/mock-data";
import type { AIMessage } from "@/types";
import { Send, Sparkles, Bot, User } from "lucide-react";
import { cn } from "@/lib/utils";

const suggestedPrompts = [
  "Plan my week",
  "Prioritize my tasks",
  "Create a gym schedule",
  "What should I focus on today?",
];

const mockResponses: Record<string, string> = {
  "plan my week":
    "Based on your current tasks and goals, here is a suggested plan for the week:\n\n**Monday:** Focus on the quarterly OKRs review and presentation slides\n**Tuesday:** Complete API integration tests and client email responses\n**Wednesday:** Deep work on Backend Refactor project\n**Thursday:** Update portfolio website and schedule dentist appointment\n**Friday:** Weekly review and planning for next week\n\nI recommend starting each day with your meditation habit and ending with 20 minutes of reading.",
  "prioritize my tasks":
    "I have analyzed your tasks using the Eisenhower Matrix:\n\n**Do First (Urgent & Important):**\n1. Prepare presentation slides (due tomorrow)\n2. Reply to client emails\n3. Review quarterly OKRs\n\n**Schedule (Important, Not Urgent):**\n1. Read 30 pages of current book\n2. Update portfolio website\n\n**Delegate:**\n1. Schedule dentist appointment\n\n**Consider Eliminating:**\n1. Clean up old subscriptions\n\nFocus on the top 3 tasks today for maximum impact!",
  "create a gym schedule":
    "Here is a balanced 5-day gym schedule:\n\n**Monday:** Upper Body (chest, shoulders, triceps)\n**Tuesday:** Lower Body (squats, lunges, calves)\n**Wednesday:** Rest / Light cardio\n**Thursday:** Pull Day (back, biceps)\n**Friday:** Full Body / HIIT\n**Weekend:** Active recovery (walking, yoga)\n\nShall I create these as recurring tasks with reminders?",
  "what should i focus on today?":
    "Based on your schedule and priorities, here is what I recommend for today:\n\n1. **Prepare presentation slides** - This is urgent and due tomorrow. Block 2 hours this morning for this.\n2. **Reply to client emails** - Quick win, do this between meetings.\n3. **Review quarterly OKRs** - Important for your career growth.\n\nYou have a 1:1 with your manager at 11 AM and Sprint Planning at 2 PM. Use the morning for deep work on the slides.\n\nDo not forget to log your meditation and exercise habits!",
};

export default function AIAssistantPage() {
  const [messages, setMessages] = useState<AIMessage[]>(mockAIMessages);
  const [input, setInput] = useState("");
  const scrollRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (scrollRef.current) {
      scrollRef.current.scrollTop = scrollRef.current.scrollHeight;
    }
  }, [messages]);

  const handleSend = (text?: string) => {
    const messageText = text || input;
    if (!messageText.trim()) return;

    const userMessage: AIMessage = {
      role: "user",
      content: messageText.trim(),
      timestamp: new Date().toISOString(),
    };

    setMessages((prev) => [...prev, userMessage]);
    setInput("");

    // Simulate AI response
    setTimeout(() => {
      const lowerInput = messageText.trim().toLowerCase();
      const matchedResponse =
        mockResponses[lowerInput] ||
        "I understand you want help with that. Let me analyze your current tasks and schedule to provide a thoughtful recommendation. In the full version, I would use Gemini AI to provide personalized advice based on your tasks, habits, and goals.";

      const aiMessage: AIMessage = {
        role: "assistant",
        content: matchedResponse,
        timestamp: new Date().toISOString(),
      };
      setMessages((prev) => [...prev, aiMessage]);
    }, 1000);
  };

  const handleVoiceResult = (transcript: string) => {
    setInput(transcript);
  };

  return (
    <div className="flex h-[calc(100vh-8rem)] flex-col">
      <div className="mb-4">
        <h1 className="text-3xl font-bold">AI Assistant</h1>
        <p className="text-muted-foreground">
          Chat with your AI productivity assistant.
        </p>
      </div>

      {/* Suggested Prompts */}
      {messages.length <= 1 && (
        <div className="mb-4 flex flex-wrap gap-2">
          {suggestedPrompts.map((prompt) => (
            <Button
              key={prompt}
              variant="outline"
              size="sm"
              className="text-xs"
              onClick={() => handleSend(prompt)}
            >
              <Sparkles className="mr-1 h-3 w-3" />
              {prompt}
            </Button>
          ))}
        </div>
      )}

      {/* Chat Messages */}
      <Card className="flex-1 overflow-hidden">
        <ScrollArea className="h-full p-4" ref={scrollRef}>
          <div className="space-y-4">
            {messages.map((message, index) => (
              <div
                key={index}
                className={cn(
                  "flex gap-3",
                  message.role === "user" && "flex-row-reverse"
                )}
              >
                <div
                  className={cn(
                    "flex h-8 w-8 shrink-0 items-center justify-center rounded-full",
                    message.role === "user"
                      ? "bg-primary text-primary-foreground"
                      : "bg-muted"
                  )}
                >
                  {message.role === "user" ? (
                    <User className="h-4 w-4" />
                  ) : (
                    <Bot className="h-4 w-4" />
                  )}
                </div>
                <div
                  className={cn(
                    "max-w-[80%] rounded-lg px-4 py-2 text-sm",
                    message.role === "user"
                      ? "bg-primary text-primary-foreground"
                      : "bg-muted"
                  )}
                >
                  <div className="whitespace-pre-wrap">{message.content}</div>
                </div>
              </div>
            ))}
          </div>
        </ScrollArea>
      </Card>

      {/* Input */}
      <div className="mt-4 flex gap-2">
        <Input
          placeholder="Ask your AI assistant..."
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={(e) => {
            if (e.key === "Enter" && !e.shiftKey) {
              e.preventDefault();
              handleSend();
            }
          }}
          className="flex-1"
        />
        <VoiceInputButton onResult={handleVoiceResult} />
        <Button onClick={() => handleSend()} disabled={!input.trim()}>
          <Send className="h-4 w-4" />
        </Button>
      </div>
    </div>
  );
}
