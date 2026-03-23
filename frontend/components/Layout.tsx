

export function Layout({ children }) {
  return (
    <div className="min-h-screen bg-[var(--palermo-bg)] text-[var(--palermo-text)]">
      <div className="max-w-6xl mx-auto px-6 py-8">
        {children}
      </div>
    </div>
  );
}