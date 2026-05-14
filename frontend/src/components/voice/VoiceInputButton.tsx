"use client";

import { useVoiceInput } from "@/hooks/useVoiceInput";
import { Button } from "@/components/ui/button";
import { Mic, MicOff } from "lucide-react";
import { cn } from "@/lib/utils";
import { useEffect } from "react";

interface VoiceInputButtonProps {
  onResult?: (transcript: string) => void;
  className?: string;
}

export function VoiceInputButton({ onResult, className }: VoiceInputButtonProps) {
  const { isListening, transcript, isSupported, startListening, stopListening } =
    useVoiceInput();

  useEffect(() => {
    if (!isListening && transcript) {
      onResult?.(transcript);
    }
  }, [isListening, transcript, onResult]);

  if (!isSupported) {
    return (
      <Button
        variant="outline"
        size="icon"
        disabled
        title="Voice input not supported in this browser"
        className={className}
      >
        <MicOff className="h-4 w-4" />
      </Button>
    );
  }

  return (
    <Button
      variant={isListening ? "destructive" : "outline"}
      size="icon"
      onClick={isListening ? stopListening : startListening}
      title={isListening ? "Stop recording" : "Start voice input"}
      className={cn(isListening && "animate-pulse", className)}
    >
      <Mic className="h-4 w-4" />
    </Button>
  );
}
