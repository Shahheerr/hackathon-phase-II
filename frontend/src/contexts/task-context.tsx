// frontend/src/contexts/task-context.tsx
'use client';

import { createContext, useContext, ReactNode, useState, useEffect } from 'react';
import { TaskRead, TaskCreate, TaskUpdate } from '@/lib/api/types';
import { TaskApi } from '@/lib/api/tasks';

interface TaskContextType {
  tasks: TaskRead[];
  loading: boolean;
  error: string | null;
  fetchTasks: (offset?: number, limit?: number, completed?: boolean) => Promise<void>;
  createTask: (taskData: TaskCreate) => Promise<TaskRead>;
  updateTask: (taskId: string, taskData: TaskUpdate) => Promise<TaskRead>;
  deleteTask: (taskId: string) => Promise<void>;
  toggleTaskCompletion: (taskId: string) => Promise<void>;
}

const TaskContext = createContext<TaskContextType | undefined>(undefined);

interface TaskProviderProps {
  children: ReactNode;
}

export const TaskProvider = ({ children }: TaskProviderProps) => {
  const [tasks, setTasks] = useState<TaskRead[]>([]);
  const [loading, setLoading] = useState<boolean>(false);
  const [error, setError] = useState<string | null>(null);

  // Fetch all tasks for the user
  const fetchTasks = async (offset: number = 0, limit: number = 20, completed?: boolean) => {
    setLoading(true);
    setError(null);
    try {
      const result = await TaskApi.getTasks(offset, limit, completed);
      setTasks(result.tasks);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to fetch tasks');
      console.error('Error fetching tasks:', err);
    } finally {
      setLoading(false);
    }
  };

  // Create a new task
  const createTask = async (taskData: TaskCreate): Promise<TaskRead> => {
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
  };

  // Update an existing task
  const updateTask = async (taskId: string, taskData: TaskUpdate): Promise<TaskRead> => {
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
  };

  // Delete a task
  const deleteTask = async (taskId: string) => {
    try {
      await TaskApi.deleteTask(taskId);
      // Update local state to remove the deleted task
      setTasks(prev => prev.filter(task => task.id !== taskId));
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to delete task');
      console.error('Error deleting task:', err);
      throw err;
    }
  };

  // Toggle task completion status
  const toggleTaskCompletion = async (taskId: string) => {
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
  };

  // Initialize tasks when the context is mounted
  useEffect(() => {
    fetchTasks();
  }, []);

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
    <TaskContext.Provider value={value}>
      {children}
    </TaskContext.Provider>
  );
};

export const useTaskContext = () => {
  const context = useContext(TaskContext);
  if (context === undefined) {
    throw new Error('useTaskContext must be used within a TaskProvider');
  }
  return context;
};