"use client";

import { useVoiceInput } from "@/hooks/useVoiceInput";
import {
  Dialog,
  DialogContent,
  DialogHeader,
  DialogTitle,
  DialogDescription,
  DialogFooter,
} from "@/components/ui/dialog";
import { Button } from "@/components/ui/button";
import { Mic, Square } from "lucide-react";
import { useEffect } from "react";

interface VoiceInputModalProps {
  open: boolean;
  onOpenChange: (open: boolean) => void;
  onResult?: (transcript: string) => void;
}

export function VoiceInputModal({ open, onOpenChange, onResult }: VoiceInputModalProps) {
  const {
    isListening,
    transcript,
    error,
    isSupported,
    startListening,
    stopListening,
    resetTranscript,
  } = useVoiceInput();

  useEffect(() => {
    if (open && !isListening && isSupported) {
      startListening();
    }
    return () => {
      if (isListening) {
        stopListening();
      }
    };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [open]);

  const handleDone = () => {
    stopListening();
    if (transcript) {
      onResult?.(transcript);
    }
    resetTranscript();
    onOpenChange(false);
  };

  const handleCancel = () => {
    stopListening();
    resetTranscript();
    onOpenChange(false);
  };

  return (
    <Dialog open={open} onOpenChange={onOpenChange}>
      <DialogContent className="sm:max-w-[400px]">
        <DialogHeader>
          <DialogTitle>Voice Input</DialogTitle>
          <DialogDescription>
            {isSupported
              ? "Speak clearly and your words will appear below."
              : "Voice input is not supported in this browser."}
          </DialogDescription>
        </DialogHeader>

        <div className="flex flex-col items-center space-y-4 py-6">
          {isListening && (
            <div className="flex items-center space-x-1">
              {[...Array(5)].map((_, i) => (
                <div
                  key={i}
                  className="h-8 w-1 animate-pulse rounded-full bg-primary"
                  style={{ animationDelay: `${i * 0.15}s` }}
                />
              ))}
            </div>
          )}

          <div className="flex h-16 w-16 items-center justify-center rounded-full bg-primary/10">
            {isListening ? (
              <Mic className="h-8 w-8 animate-pulse text-primary" />
            ) : (
              <Mic className="h-8 w-8 text-muted-foreground" />
            )}
          </div>

          <div className="min-h-[60px] w-full rounded-md border bg-muted/50 p-3 text-sm">
            {transcript || (
              <span className="text-muted-foreground">
                {isListening ? "Listening..." : "Press Start to begin"}
              </span>
            )}
          </div>

          {error && <p className="text-xs text-red-500">{error}</p>}
        </div>

        <DialogFooter>
          <Button variant="outline" onClick={handleCancel}>
            Cancel
          </Button>
          {isListening ? (
            <Button variant="destructive" onClick={stopListening}>
              <Square className="mr-2 h-4 w-4" />
              Stop
            </Button>
          ) : (
            <Button onClick={handleDone} disabled={!transcript}>
              Done
            </Button>
          )}
        </DialogFooter>
      </DialogContent>
    </Dialog>
  );
}
