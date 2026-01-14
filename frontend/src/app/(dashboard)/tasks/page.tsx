// frontend/src/app/(dashboard)/tasks/page.tsx
'use client';

import { TaskQueryProvider, useTaskContext } from '@/contexts/task-query-context';
import TaskForm from '@/components/task-form';
import TaskList from '@/components/task-list';
import TaskStats from '@/components/task-stats';

// Wrapper component to provide the query context
function TaskDashboardContent() {
  const { tasks } = useTaskContext();

  // Calculate stats
  const totalTasks = tasks.length;
  const completedTasks = tasks.filter(t => t.completed).length;
  const activeTasks = totalTasks - completedTasks;

  return (
    <div className="space-y-8">
      {/* Header */}
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
        <div>
          <h1 className="text-3xl font-bold bg-gradient-to-r from-gray-900 via-indigo-800 to-purple-800 bg-clip-text text-transparent">
            Task Dashboard
          </h1>
          <p className="mt-1 text-gray-500">
            Manage your tasks efficiently and stay productive
          </p>
        </div>

        {/* Quick Stats */}
        <div className="flex items-center space-x-4">
          <div className="flex items-center space-x-2 px-4 py-2 bg-white rounded-xl shadow-sm border border-gray-100">
            <span className="text-2xl font-bold text-indigo-600">{totalTasks}</span>
            <span className="text-sm text-gray-500">Total</span>
          </div>
          <div className="flex items-center space-x-2 px-4 py-2 bg-white rounded-xl shadow-sm border border-gray-100">
            <span className="text-2xl font-bold text-amber-500">{activeTasks}</span>
            <span className="text-sm text-gray-500">Active</span>
          </div>
          <div className="flex items-center space-x-2 px-4 py-2 bg-white rounded-xl shadow-sm border border-gray-100">
            <span className="text-2xl font-bold text-emerald-500">{completedTasks}</span>
            <span className="text-sm text-gray-500">Done</span>
          </div>
        </div>
      </div>

      {/* Main Content Grid */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        {/* Task Form - Sidebar */}
        <div className="lg:col-span-1">
          <TaskForm onTaskCreated={() => console.log('Task created')} />
          <TaskStats />
        </div>

        {/* Task List - Main Area */}
        <div className="lg:col-span-2">
          <TaskList />
        </div>
      </div>
    </div>
  );
}

export default function TaskDashboardPage() {
  return (
    <TaskQueryProvider>
      <TaskDashboardContent />
    </TaskQueryProvider>
  );
}