// frontend/src/components/task-stats.tsx
'use client';

import { useTaskContext } from '@/contexts/task-query-context';

export default function TaskStats() {
  const { tasks } = useTaskContext();

  const totalTasks = tasks.length;
  const completedTasks = tasks.filter(t => t.completed).length;
  const activeTasks = totalTasks - completedTasks;
  const completionRate = totalTasks > 0 ? Math.round((completedTasks / totalTasks) * 100) : 0;

  return (
    <div className="mt-6 bg-white rounded-2xl shadow-sm border border-gray-100 overflow-hidden">
      {/* Header */}
      <div className="px-6 py-4 border-b border-gray-100">
        <h3 className="text-sm font-semibold text-gray-900 flex items-center space-x-2">
          <svg className="w-4 h-4 text-indigo-500" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z" />
          </svg>
          <span>Progress Overview</span>
        </h3>
      </div>

      <div className="p-6 space-y-5">
        {/* Completion Progress */}
        <div>
          <div className="flex justify-between items-center mb-2">
            <span className="text-sm text-gray-600">Completion Rate</span>
            <span className="text-sm font-bold text-indigo-600">{completionRate}%</span>
          </div>
          <div className="h-2.5 bg-gray-100 rounded-full overflow-hidden">
            <div
              className="h-full bg-gradient-to-r from-indigo-500 to-purple-500 rounded-full transition-all duration-500 ease-out"
              style={{ width: `${completionRate}%` }}
            />
          </div>
        </div>

        {/* Stats Grid */}
        <div className="grid grid-cols-3 gap-3">
          <div className="text-center p-3 bg-gray-50 rounded-xl">
            <div className="text-2xl font-bold text-gray-900">{totalTasks}</div>
            <div className="text-xs text-gray-500 mt-0.5">Total</div>
          </div>
          <div className="text-center p-3 bg-amber-50 rounded-xl">
            <div className="text-2xl font-bold text-amber-600">{activeTasks}</div>
            <div className="text-xs text-amber-600/70 mt-0.5">Active</div>
          </div>
          <div className="text-center p-3 bg-emerald-50 rounded-xl">
            <div className="text-2xl font-bold text-emerald-600">{completedTasks}</div>
            <div className="text-xs text-emerald-600/70 mt-0.5">Done</div>
          </div>
        </div>

        {/* Motivational Message */}
        {totalTasks > 0 && (
          <div className="pt-3 border-t border-gray-100">
            <p className="text-sm text-gray-500 text-center">
              {completionRate === 100 ? (
                <span className="text-emerald-600 font-medium">🎉 Excellent! All tasks completed!</span>
              ) : completionRate >= 75 ? (
                <span className="text-indigo-600">Almost there! Keep up the momentum!</span>
              ) : completionRate >= 50 ? (
                <span className="text-indigo-600">Halfway done! You&apos;re making progress!</span>
              ) : completionRate > 0 ? (
                <span className="text-gray-600">Good start! Keep going!</span>
              ) : (
                <span className="text-gray-500">Ready to be productive?</span>
              )}
            </p>
          </div>
        )}
      </div>
    </div>
  );
}