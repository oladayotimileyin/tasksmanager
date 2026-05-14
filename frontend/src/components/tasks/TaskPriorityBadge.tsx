import { Badge } from "@/components/ui/badge";
import { cn } from "@/lib/utils";

interface TaskPriorityBadgeProps {
  priority: "low" | "medium" | "high" | "urgent";
}

const priorityConfig = {
  urgent: { label: "Urgent", className: "bg-red-500 text-white hover:bg-red-600" },
  high: { label: "High", className: "bg-orange-500 text-white hover:bg-orange-600" },
  medium: { label: "Medium", className: "bg-yellow-500 text-white hover:bg-yellow-600" },
  low: { label: "Low", className: "bg-green-500 text-white hover:bg-green-600" },
};

export function TaskPriorityBadge({ priority }: TaskPriorityBadgeProps) {
  const config = priorityConfig[priority];
  return (
    <Badge className={cn("border-none", config.className)}>
      {config.label}
    </Badge>
  );
}
