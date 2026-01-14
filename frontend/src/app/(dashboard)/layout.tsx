// frontend/src/app/(dashboard)/layout.tsx
import { ReactNode } from 'react';
import Navigation from '@/components/navigation';
import ProtectedRoute from '@/components/protected-route';

export default function DashboardLayout({
  children,
}: {
  children: ReactNode;
}) {
  return (
    <ProtectedRoute>
      <div className="min-h-screen bg-gradient-to-br from-gray-50 via-indigo-50/30 to-purple-50/30">
        {/* Navigation */}
        <Navigation />

        {/* Main content */}
        <main className="py-8">
          <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            {children}
          </div>
        </main>

        {/* Footer */}
        <footer className="py-6 border-t border-gray-100 bg-white/50">
          <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <p className="text-center text-sm text-gray-500">
              © 2026 TaskFlow. Built with Next.js, FastAPI & Neon PostgreSQL.
            </p>
          </div>
        </footer>
      </div>
    </ProtectedRoute>
  );
}