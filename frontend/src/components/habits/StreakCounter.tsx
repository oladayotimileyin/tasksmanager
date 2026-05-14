import { cn } from "@/lib/utils";

interface StreakCounterProps {
  current: number;
  best: number;
  className?: string;
}

export function StreakCounter({ current, best, className }: StreakCounterProps) {
  return (
    <span className={cn("inline-flex items-center gap-1 text-xs", className)}>
      <span role="img" aria-label="streak">
        🔥
      </span>
      <span className="font-semibold">{current}</span>
      <span className="text-muted-foreground">/ best {best}</span>
    </span>
  );
}
