"use client"

import Link from "next/link"
import { usePathname } from "next/navigation"
import { cn } from "@/lib/utils"
import { Button } from "@/components/ui/button"
import { ScrollArea } from "@/components/ui/scroll-area"

const sidebarItems = [
  { title: "Dashboard", href: "/", icon: "LayoutDashboard" },
  { title: "Tasks", href: "/tasks", icon: "CheckSquare" },
  { title: "Calendar", href: "/calendar", icon: "Calendar" },
  { title: "Habits", href: "/habits", icon: "Repeat" },
  { title: "Projects", href: "/projects", icon: "FolderKanban" },
  { title: "AI Assistant", href: "/ai-assistant", icon: "Bot" },
  { title: "Analytics", href: "/analytics", icon: "BarChart3" },
  { title: "Settings", href: "/settings", icon: "Settings" },
]

export function Sidebar() {
  const pathname = usePathname()

  return (
    <div className="hidden border-r bg-background md:block md:w-64">
      <div className="flex h-full flex-col">
        <div className="flex h-14 items-center border-b px-4">
          <Link href="/" className="flex items-center space-x-2">
            <span className="text-xl font-bold">AI Life OS</span>
          </Link>
        </div>
        <ScrollArea className="flex-1 px-3 py-4">
          <nav className="space-y-1">
            {sidebarItems.map((item) => (
              <Button
                key={item.href}
                variant={pathname === item.href ? "secondary" : "ghost"}
                className={cn(
                  "w-full justify-start",
                  pathname === item.href && "bg-secondary"
                )}
                asChild
              >
                <Link href={item.href}>
                  <span>{item.title}</span>
                </Link>
              </Button>
            ))}
          </nav>
        </ScrollArea>
      </div>
    </div>
  )
}
