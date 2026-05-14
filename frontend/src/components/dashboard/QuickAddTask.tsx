"use client";

import { useState } from "react";
import { Input } from "@/components/ui/input";
import { Button } from "@/components/ui/button";
import { VoiceInputButton } from "@/components/voice/VoiceInputButton";
import { Plus } from "lucide-react";

interface QuickAddTaskProps {
  onAdd?: (title: string) => void;
}

export function QuickAddTask({ onAdd }: QuickAddTaskProps) {
  const [title, setTitle] = useState("");

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (title.trim()) {
      onAdd?.(title.trim());
      setTitle("");
    }
  };

  const handleVoiceResult = (transcript: string) => {
    setTitle(transcript);
  };

  return (
    <form onSubmit={handleSubmit} className="flex gap-2">
      <Input
        placeholder="Quick add a task..."
        value={title}
        onChange={(e) => setTitle(e.target.value)}
        className="flex-1"
      />
      <VoiceInputButton onResult={handleVoiceResult} />
      <Button type="submit" size="icon" disabled={!title.trim()}>
        <Plus className="h-4 w-4" />
      </Button>
    </form>
  );
}
