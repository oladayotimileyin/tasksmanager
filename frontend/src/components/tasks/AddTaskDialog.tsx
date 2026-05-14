"use client";

import { useState } from "react";
import {
  Dialog,
  DialogContent,
  DialogHeader,
  DialogTitle,
  DialogDescription,
  DialogFooter,
} from "@/components/ui/dialog";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { VoiceInputButton } from "@/components/voice/VoiceInputButton";
import { Sparkles } from "lucide-react";

interface AddTaskDialogProps {
  open: boolean;
  onOpenChange: (open: boolean) => void;
  onAdd?: (task: {
    title: string;
    priority: string;
    category: string;
    due_date: string;
  }) => void;
}

export function AddTaskDialog({ open, onOpenChange, onAdd }: AddTaskDialogProps) {
  const [mode, setMode] = useState<"manual" | "ai">("manual");
  const [title, setTitle] = useState("");
  const [priority, setPriority] = useState("medium");
  const [category, setCategory] = useState("");
  const [dueDate, setDueDate] = useState("");
  const [aiInput, setAiInput] = useState("");

  const handleSubmit = () => {
    if (mode === "manual" && title.trim()) {
      onAdd?.({ title, priority, category, due_date: dueDate });
    } else if (mode === "ai" && aiInput.trim()) {
      onAdd?.({ title: aiInput, priority: "medium", category: "", due_date: "" });
    }
    resetForm();
    onOpenChange(false);
  };

  const resetForm = () => {
    setTitle("");
    setPriority("medium");
    setCategory("");
    setDueDate("");
    setAiInput("");
  };

  const handleVoiceResult = (transcript: string) => {
    if (mode === "ai") {
      setAiInput(transcript);
    } else {
      setTitle(transcript);
    }
  };

  return (
    <Dialog open={open} onOpenChange={onOpenChange}>
      <DialogContent className="sm:max-w-[425px]">
        <DialogHeader>
          <DialogTitle>Add New Task</DialogTitle>
          <DialogDescription>
            Create a task manually or use AI to parse natural language.
          </DialogDescription>
        </DialogHeader>

        <div className="flex gap-2 pb-2">
          <Button
            variant={mode === "manual" ? "default" : "outline"}
            size="sm"
            onClick={() => setMode("manual")}
          >
            Manual
          </Button>
          <Button
            variant={mode === "ai" ? "default" : "outline"}
            size="sm"
            onClick={() => setMode("ai")}
          >
            <Sparkles className="mr-1 h-3 w-3" />
            AI Parse
          </Button>
        </div>

        {mode === "manual" ? (
          <div className="space-y-4">
            <div className="space-y-2">
              <label className="text-sm font-medium">Title</label>
              <div className="flex gap-2">
                <Input
                  placeholder="Task title..."
                  value={title}
                  onChange={(e) => setTitle(e.target.value)}
                />
                <VoiceInputButton onResult={handleVoiceResult} />
              </div>
            </div>
            <div className="space-y-2">
              <label className="text-sm font-medium">Priority</label>
              <select
                className="flex h-9 w-full rounded-md border border-input bg-transparent px-3 py-1 text-sm shadow-sm"
                value={priority}
                onChange={(e) => setPriority(e.target.value)}
              >
                <option value="low">Low</option>
                <option value="medium">Medium</option>
                <option value="high">High</option>
                <option value="urgent">Urgent</option>
              </select>
            </div>
            <div className="space-y-2">
              <label className="text-sm font-medium">Category</label>
              <Input
                placeholder="e.g. Work, Personal, Health"
                value={category}
                onChange={(e) => setCategory(e.target.value)}
              />
            </div>
            <div className="space-y-2">
              <label className="text-sm font-medium">Due Date</label>
              <Input
                type="date"
                value={dueDate}
                onChange={(e) => setDueDate(e.target.value)}
              />
            </div>
          </div>
        ) : (
          <div className="space-y-4">
            <div className="space-y-2">
              <label className="text-sm font-medium">
                Describe your task in natural language
              </label>
              <div className="flex gap-2">
                <Input
                  placeholder="e.g. Finish report by Friday, high priority"
                  value={aiInput}
                  onChange={(e) => setAiInput(e.target.value)}
                />
                <VoiceInputButton onResult={handleVoiceResult} />
              </div>
              <p className="text-xs text-muted-foreground">
                AI will extract the task details automatically
              </p>
            </div>
          </div>
        )}

        <DialogFooter>
          <Button variant="outline" onClick={() => onOpenChange(false)}>
            Cancel
          </Button>
          <Button onClick={handleSubmit}>Add Task</Button>
        </DialogFooter>
      </DialogContent>
    </Dialog>
  );
}
