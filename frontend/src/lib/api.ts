// API client for communicating with the backend

import axios, { AxiosError } from 'axios';
import type { 
  Task, 
  TaskCreate, 
  PrioritizationRequest, 
  PrioritizationResponse,
  ReminderResponse,
  ApiError
} from '@/types/task';

const API_BASE_URL = process.env.NEXT_PUBLIC_BACKEND_API_URL || 'http://localhost:8000';

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
  timeout: 10000,
});

// Error handler helper
const handleApiError = (error: AxiosError<ApiError>): never => {
  if (error.response) {
    throw new Error(error.response.data.message || 'An error occurred');
  } else if (error.request) {
    throw new Error('No response from server. Please check your connection.');
  } else {
    throw new Error('Request failed. Please try again.');
  }
};

// API methods
export const api = {
  // Create a new task
  createTask: async (task: TaskCreate): Promise<Task> => {
    try {
      const response = await apiClient.post<Task>('/api/tasks', task);
      return response.data;
    } catch (error) {
      return handleApiError(error as AxiosError<ApiError>);
    }
  },

  // Get all tasks
  getTasks: async (): Promise<Task[]> => {
    try {
      const response = await apiClient.get<Task[]>('/api/tasks');
      return response.data;
    } catch (error) {
      return handleApiError(error as AxiosError<ApiError>);
    }
  },

  // Prioritize tasks using AI
  prioritizeTasks: async (request: PrioritizationRequest): Promise<PrioritizationResponse> => {
    try {
      const response = await apiClient.post<PrioritizationResponse>(
        '/api/tasks/prioritize',
        request
      );
      return response.data;
    } catch (error) {
      return handleApiError(error as AxiosError<ApiError>);
    }
  },

  // Update task status
  updateTaskStatus: async (taskId: string, status: Task['status']): Promise<Task> => {
    try {
      const response = await apiClient.patch<Task>(`/api/tasks/${taskId}/status`, { status });
      return response.data;
    } catch (error) {
      return handleApiError(error as AxiosError<ApiError>);
    }
  },

  // Generate reminder for a task
  generateReminder: async (taskId: string): Promise<ReminderResponse> => {
    try {
      const response = await apiClient.post<ReminderResponse>(
        `/api/reminders/generate/${taskId}`
      );
      return response.data;
    } catch (error) {
      return handleApiError(error as AxiosError<ApiError>);
    }
  },
};
