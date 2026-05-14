export default function LoginPage() {
  return (
    <div className="flex min-h-screen items-center justify-center">
      <div className="w-full max-w-md space-y-8 p-8">
        <div className="text-center">
          <h1 className="text-2xl font-bold">Sign in to AI Life OS</h1>
          <p className="mt-2 text-muted-foreground">
            Enter your credentials to access your dashboard
          </p>
        </div>
        {/* Login form will be implemented with Clerk */}
      </div>
    </div>
  )
}
