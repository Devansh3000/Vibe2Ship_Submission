// Type definitions for tasks and related entities

export interface Task {
  id: string;
  title: string;
  description: string;
  deadline: string;
  priority: 'critical' | 'high' | 'medium' | 'low';
  urgencyScore: number;
  impactScore: number;
  status: 'pending' | 'in_progress' | 'completed';
  actionSuggestions: string[];
  createdAt?: string;
  updatedAt?: string;
}

export interface TaskCreate {
  title: string;
  description: string;
  deadline: string;
}

export interface PrioritizationRequest {
  tasks: TaskCreate[];
}

export interface PrioritizationResponse {
  tasks: Task[];
}

export interface Reminder {
  id: string;
  taskId: string;
  notificationText: string;
  templateType: 'email' | 'sms';
  templateContent: string;
  scheduledAt?: string;
  sent: boolean;
}

export interface ReminderResponse {
  notificationText: string;
  emailTemplate: string;
  smsTemplate: string;
}

export interface ApiError {
  message: string;
  code: string;
  details?: Record<string, any>;
}
