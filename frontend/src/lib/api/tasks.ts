// frontend/src/lib/api/tasks.ts
import { TaskRead, TaskCreate, TaskUpdate } from './types';

const API_BASE_URL = ''; // Relative path for proxy

interface TasksResponse {
  tasks: TaskRead[];
  total: number;
  limit: number;
  offset: number;
}

export const TaskApi = {
  // Get all tasks with optional pagination, filtering, and sorting
  getTasks: async (
    offset: number = 0, 
    limit: number = 20, 
    completed?: boolean,
    sortBy: string = 'created_at',
    order: 'asc' | 'desc' = 'desc'
  ): Promise<TasksResponse> => {
    const params = new URLSearchParams({
      offset: offset.toString(),
      limit: limit.toString(),
      sort_by: sortBy,
      order: order
    });

    if (completed !== undefined) {
      params.append('completed', completed.toString());
    }

    const response = await fetch(`${API_BASE_URL}/api/tasks?${params.toString()}`, {
      method: 'GET',
      headers: {
        'Content-Type': 'application/json',
      },
    });

    if (!response.ok) {
      const errorData = await response.json().catch(() => ({}));
      throw new Error(errorData.detail || 'Failed to fetch tasks');
    }

    // Backend returns { success: true, data: { tasks: [], total: ... } }
    const result = await response.json();
    return result.data;
  },

  // Create a new task
  createTask: async (taskData: TaskCreate): Promise<TaskRead> => {
    const response = await fetch(`${API_BASE_URL}/api/tasks`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(taskData),
    });

    if (!response.ok) {
      const errorData = await response.json().catch(() => ({}));
      throw new Error(errorData.detail || 'Failed to create task');
    }

    // Backend returns task directly for create? No, check router.
    // Router returns TaskRead directly: response_model=TaskRead
    // Wait, let's verify backend create_task return type.
    return response.json();
  },

  // Update a task
  updateTask: async (taskId: string, taskData: TaskUpdate): Promise<TaskRead> => {
    const response = await fetch(`${API_BASE_URL}/api/tasks/${taskId}`, {
      method: 'PATCH',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(taskData),
    });

    if (!response.ok) {
      const errorData = await response.json().catch(() => ({}));
      throw new Error(errorData.detail || 'Failed to update task');
    }

    // Backend returns { success: true, data: task, message: ... }
    const result = await response.json();
    return result.data;
  },

  // Delete a task
  deleteTask: async (taskId: string): Promise<void> => {
    const response = await fetch(`${API_BASE_URL}/api/tasks/${taskId}`, {
      method: 'DELETE',
      headers: {
        'Content-Type': 'application/json',
      },
    });

    if (!response.ok && response.status !== 204) {
      const errorData = await response.json().catch(() => ({}));
      throw new Error(errorData.detail || 'Failed to delete task');
    }
  },
};
