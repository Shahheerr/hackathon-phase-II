// frontend/src/contexts/task-query-context.tsx
'use client';

import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import { createContext, useContext, ReactNode, useState, useCallback } from 'react';
import { TaskRead, TaskCreate, TaskUpdate } from '@/lib/api/types';
import { TaskApi } from '@/lib/api/tasks';

// Define the context type to match the original TaskContext
interface TaskContextType {
  tasks: TaskRead[];
  loading: boolean;
  error: string | null;
  fetchTasks: (offset?: number, limit?: number, completed?: boolean, sortBy?: string, order?: 'asc' | 'desc') => Promise<void>;
  createTask: (taskData: TaskCreate) => Promise<TaskRead>;
  updateTask: (taskId: string, taskData: TaskUpdate) => Promise<TaskRead>;
  deleteTask: (taskId: string) => Promise<void>;
  toggleTaskCompletion: (taskId: string) => Promise<void>;
}

const TaskContext = createContext<TaskContextType | undefined>(undefined);

// Create a single query client instance
export const queryClient = new QueryClient({
  defaultOptions: {
    queries: {
      staleTime: 5 * 60 * 1000, // 5 minutes
    },
  },
});

// Task Query Provider component that also provides TaskContext
export const TaskQueryProvider = ({ children }: { children: ReactNode }) => {
  const [tasks, setTasks] = useState<TaskRead[]>([]);
  const [loading, setLoading] = useState<boolean>(false);
  const [error, setError] = useState<string | null>(null);

  // Fetch all tasks for the user - memoized with useCallback to prevent infinite loops
  const fetchTasks = useCallback(async (
    offset: number = 0,
    limit: number = 50,
    completed?: boolean,
    sortBy: string = 'created_at',
    order: 'asc' | 'desc' = 'desc'
  ) => {
    setLoading(true);
    setError(null);
    try {
      const result = await TaskApi.getTasks(offset, limit, completed, sortBy, order);
      setTasks(result.tasks || []);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to fetch tasks');
      console.error('Error fetching tasks:', err);
    } finally {
      setLoading(false);
    }
  }, []);

  // Create a new task
  const createTask = useCallback(async (taskData: TaskCreate): Promise<TaskRead> => {
    try {
      const newTask = await TaskApi.createTask(taskData);
      // Update local state to reflect the new task
      setTasks(prev => [newTask, ...prev]);
      return newTask;
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to create task');
      console.error('Error creating task:', err);
      throw err;
    }
  }, []);

  // Update an existing task
  const updateTask = useCallback(async (taskId: string, taskData: TaskUpdate): Promise<TaskRead> => {
    try {
      const updatedTask = await TaskApi.updateTask(taskId, taskData);
      // Update local state to reflect the changes
      setTasks(prev => prev.map(task => task.id === taskId ? updatedTask : task));
      return updatedTask;
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to update task');
      console.error('Error updating task:', err);
      throw err;
    }
  }, []);

  // Delete a task
  const deleteTask = useCallback(async (taskId: string) => {
    try {
      await TaskApi.deleteTask(taskId);
      // Update local state to remove the deleted task
      setTasks(prev => prev.filter(task => task.id !== taskId));
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to delete task');
      console.error('Error deleting task:', err);
      throw err;
    }
  }, []);

  // Toggle task completion status
  const toggleTaskCompletion = useCallback(async (taskId: string) => {
    const task = tasks.find(t => t.id === taskId);
    if (!task) return;

    try {
      const updatedTask = await TaskApi.updateTask(taskId, {
        completed: !task.completed
      });
      // Update local state to reflect the change
      setTasks(prev => prev.map(t => t.id === taskId ? updatedTask : t));
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to update task');
      console.error('Error toggling task completion:', err);
      throw err;
    }
  }, [tasks]);

  const value = {
    tasks,
    loading,
    error,
    fetchTasks,
    createTask,
    updateTask,
    deleteTask,
    toggleTaskCompletion,
  };

  return (
    <QueryClientProvider client={queryClient}>
      <TaskContext.Provider value={value}>
        {children}
      </TaskContext.Provider>
    </QueryClientProvider>
  );
};

export const useTaskContext = () => {
  const context = useContext(TaskContext);
  if (context === undefined) {
    throw new Error('useTaskContext must be used within a TaskProvider');
  }
  return context;
};