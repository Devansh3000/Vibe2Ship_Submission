// Voice input component using Web Speech API

'use client';

import { useEffect } from 'react';
import { useVoiceInput } from '@/hooks/useVoiceInput';

interface VoiceInputProps {
  onTranscribe: (text: string) => void;
  className?: string;
}

export default function VoiceInput({ onTranscribe, className = '' }: VoiceInputProps) {
  const {
    isListening,
    transcript,
    isSupported,
    error,
    startListening,
    stopListening,
    resetTranscript,
  } = useVoiceInput();

  // Pass transcript to parent when it changes
  useEffect(() => {
    if (transcript) {
      onTranscribe(transcript);
    }
  }, [transcript, onTranscribe]);

  if (!isSupported) {
    return null; // Hide component if not supported
  }

  return (
    <div className={`flex items-center gap-2 ${className}`}>
      <button
        type="button"
        onClick={isListening ? stopListening : startListening}
        className={`px-4 py-2 rounded-lg font-medium transition-all ${
          isListening
            ? 'bg-red-500 hover:bg-red-600 text-white animate-pulse'
            : 'bg-blue-500 hover:bg-blue-600 text-white'
        }`}
        aria-label={isListening ? 'Stop listening' : 'Start voice input'}
      >
        {isListening ? (
          <span className="flex items-center gap-2">
            <svg className="w-5 h-5" fill="currentColor" viewBox="0 0 20 20">
              <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zM8 7a1 1 0 00-1 1v4a1 1 0 001 1h4a1 1 0 001-1V8a1 1 0 00-1-1H8z" clipRule="evenodd" />
            </svg>
            Stop
          </span>
        ) : (
          <span className="flex items-center gap-2">
            <svg className="w-5 h-5" fill="currentColor" viewBox="0 0 20 20">
              <path fillRule="evenodd" d="M7 4a3 3 0 016 0v4a3 3 0 11-6 0V4zm4 10.93A7.001 7.001 0 0017 8a1 1 0 10-2 0A5 5 0 015 8a1 1 0 00-2 0 7.001 7.001 0 006 6.93V17H6a1 1 0 100 2h8a1 1 0 100-2h-3v-2.07z" clipRule="evenodd" />
            </svg>
            Voice Input
          </span>
        )}
      </button>

      {isListening && (
        <span className="text-sm text-gray-600 animate-pulse">
          Listening...
        </span>
      )}

      {error && (
        <span className="text-sm text-red-500">
          {error}
        </span>
      )}
    </div>
  );
}
