// Main page component

'use client';

import { useState, useEffect, useCallback } from 'react';
import Dashboard from '@/components/Dashboard';
import TaskInput from '@/components/TaskInput';
import { api } from '@/lib/api';
import type { Task, TaskCreate } from '@/types/task';

export default function Home() {
  const [tasks, setTasks] = useState<Task[]>([]);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [reminderMessage, setReminderMessage] = useState<string | null>(null);

  // Load tasks on mount
  useEffect(() => {
    loadTasks();
  }, []);

  const loadTasks = useCallback(async () => {
    setIsLoading(true);
    setError(null);
    try {
      const fetchedTasks = await api.getTasks();
      setTasks(fetchedTasks);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to load tasks');
    } finally {
      setIsLoading(false);
    }
  }, []);

  const handleCreateTask = async (task: TaskCreate) => {
    setIsLoading(true);
    setError(null);
    try {
      const newTask = await api.createTask(task);
      
      // Prioritize all tasks after adding new one
      const allTasks = [...tasks, newTask];
      const prioritizationRequest = {
        tasks: allTasks.map(t => ({
          title: t.title,
          description: t.description,
          deadline: t.deadline,
        })),
      };
      
      const result = await api.prioritizeTasks(prioritizationRequest);
      setTasks(result.tasks);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to create task');
    } finally {
      setIsLoading(false);
    }
  };

  const handleStatusChange = async (taskId: string, status: Task['status']) => {
    try {
      const updatedTask = await api.updateTaskStatus(taskId, status);
      setTasks(tasks.map(t => t.id === taskId ? updatedTask : t));
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to update task status');
    }
  };

  const handleGenerateReminder = async (taskId: string) => {
    try {
      const reminder = await api.generateReminder(taskId);
      setReminderMessage(
        `Reminder generated!\n\nNotification: ${reminder.notificationText}\n\n` +
        `Email Template:\n${reminder.emailTemplate}\n\n` +
        `SMS Template:\n${reminder.smsTemplate}`
      );
      // Auto-hide after 10 seconds
      setTimeout(() => setReminderMessage(null), 10000);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to generate reminder');
    }
  };

  return (
    <div className="space-y-8">
      {/* Error message */}
      {error && (
        <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded relative">
          <strong className="font-bold">Error: </strong>
          <span className="block sm:inline">{error}</span>
          <button
            onClick={() => setError(null)}
            className="absolute top-0 bottom-0 right-0 px-4 py-3"
          >
            <svg className="fill-current h-6 w-6 text-red-500" role="button" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20">
              <path d="M14.348 14.849a1.2 1.2 0 0 1-1.697 0L10 11.819l-2.651 3.029a1.2 1.2 0 1 1-1.697-1.697l2.758-3.15-2.759-3.152a1.2 1.2 0 1 1 1.697-1.697L10 8.183l2.651-3.031a1.2 1.2 0 1 1 1.697 1.697l-2.758 3.152 2.758 3.15a1.2 1.2 0 0 1 0 1.698z"/>
            </svg>
          </button>
        </div>
      )}

      {/* Reminder message */}
      {reminderMessage && (
        <div className="bg-green-100 border border-green-400 text-green-700 px-4 py-3 rounded relative">
          <pre className="whitespace-pre-wrap text-sm">{reminderMessage}</pre>
          <button
            onClick={() => setReminderMessage(null)}
            className="absolute top-0 bottom-0 right-0 px-4 py-3"
          >
            <svg className="fill-current h-6 w-6 text-green-500" role="button" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20">
              <path d="M14.348 14.849a1.2 1.2 0 0 1-1.697 0L10 11.819l-2.651 3.029a1.2 1.2 0 1 1-1.697-1.697l2.758-3.15-2.759-3.152a1.2 1.2 0 1 1 1.697-1.697L10 8.183l2.651-3.031a1.2 1.2 0 1 1 1.697 1.697l-2.758 3.152 2.758 3.15a1.2 1.2 0 0 1 0 1.698z"/>
            </svg>
          </button>
        </div>
      )}

      {/* Task input form */}
      <TaskInput onSubmit={handleCreateTask} isLoading={isLoading} />

      {/* Task dashboard */}
      <Dashboard
        tasks={tasks}
        onRefresh={loadTasks}
        onStatusChange={handleStatusChange}
        onGenerateReminder={handleGenerateReminder}
        isLoading={isLoading}
      />
    </div>
  );
}
