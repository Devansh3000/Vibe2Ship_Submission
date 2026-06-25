// Individual task card component

'use client';

import { useState } from 'react';
import type { Task } from '@/types/task';

interface TaskCardProps {
  task: Task;
  onStatusChange: (taskId: string, status: Task['status']) => void;
  onGenerateReminder: (taskId: string) => void;
}

export default function TaskCard({ task, onStatusChange, onGenerateReminder }: TaskCardProps) {
  const [isExpanded, setIsExpanded] = useState(false);

  const priorityColors = {
    critical: 'bg-red-100 border-red-500 text-red-800',
    high: 'bg-orange-100 border-orange-500 text-orange-800',
    medium: 'bg-yellow-100 border-yellow-500 text-yellow-800',
    low: 'bg-green-100 border-green-500 text-green-800',
  };

  const statusColors = {
    pending: 'bg-gray-200 text-gray-700',
    in_progress: 'bg-blue-200 text-blue-700',
    completed: 'bg-green-200 text-green-700',
  };

  const formatDeadline = (deadline: string) => {
    const date = new Date(deadline);
    return date.toLocaleString('en-US', {
      month: 'short',
      day: 'numeric',
      year: 'numeric',
      hour: '2-digit',
      minute: '2-digit',
    });
  };

  return (
    <div className={`border-l-4 rounded-lg p-4 ${priorityColors[task.priority]}`}>
      <div className="flex items-start justify-between">
        <div className="flex-1">
          <div className="flex items-center gap-2 mb-2">
            <h3 className="text-lg font-bold">{task.title}</h3>
            <span className={`text-xs px-2 py-1 rounded-full font-medium ${statusColors[task.status]}`}>
              {task.status.replace('_', ' ').toUpperCase()}
            </span>
          </div>

          <p className="text-sm mb-2">{task.description}</p>

          <div className="flex items-center gap-4 text-sm mb-2">
            <span className="flex items-center gap-1">
              <svg className="w-4 h-4" fill="currentColor" viewBox="0 0 20 20">
                <path fillRule="evenodd" d="M6 2a1 1 0 00-1 1v1H4a2 2 0 00-2 2v10a2 2 0 002 2h12a2 2 0 002-2V6a2 2 0 00-2-2h-1V3a1 1 0 10-2 0v1H7V3a1 1 0 00-1-1zm0 5a1 1 0 000 2h8a1 1 0 100-2H6z" clipRule="evenodd" />
              </svg>
              {formatDeadline(task.deadline)}
            </span>
            <span className="font-medium">Priority: {task.priority.toUpperCase()}</span>
          </div>

          <div className="flex gap-2 text-xs">
            <span className="bg-white px-2 py-1 rounded">
              Urgency: {task.urgencyScore}
            </span>
            <span className="bg-white px-2 py-1 rounded">
              Impact: {task.impactScore}
            </span>
          </div>

          {/* Action suggestions */}
          {task.actionSuggestions && task.actionSuggestions.length > 0 && (
            <div className="mt-3">
              <button
                onClick={() => setIsExpanded(!isExpanded)}
                className="text-sm font-medium underline hover:no-underline"
              >
                {isExpanded ? 'Hide' : 'Show'} Action Suggestions ({task.actionSuggestions.length})
              </button>
              {isExpanded && (
                <ul className="mt-2 space-y-1 list-disc list-inside text-sm">
                  {task.actionSuggestions.map((suggestion, index) => (
                    <li key={index}>{suggestion}</li>
                  ))}
                </ul>
              )}
            </div>
          )}
        </div>

        {/* Actions */}
        <div className="flex flex-col gap-2 ml-4">
          <select
            value={task.status}
            onChange={(e) => onStatusChange(task.id, e.target.value as Task['status'])}
            className="text-xs px-2 py-1 border border-gray-300 rounded bg-white"
          >
            <option value="pending">Pending</option>
            <option value="in_progress">In Progress</option>
            <option value="completed">Completed</option>
          </select>

          <button
            onClick={() => onGenerateReminder(task.id)}
            className="text-xs px-2 py-1 bg-white hover:bg-gray-100 border border-gray-300 rounded transition-colors"
            title="Generate reminder"
          >
            📧 Reminder
          </button>
        </div>
      </div>
    </div>
  );
}
