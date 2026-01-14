// frontend/src/components/keyboard-shortcuts.tsx
'use client';

import { useEffect } from 'react';

interface KeyboardShortcutsProps {
  onCreateTask?: () => void;
  onRefreshTasks?: () => void;
}

export default function KeyboardShortcuts({ onCreateTask, onRefreshTasks }: KeyboardShortcutsProps) {
  useEffect(() => {
    const handleKeyDown = (e: KeyboardEvent) => {
      // Ctrl/Cmd + N to create new task
      if ((e.ctrlKey || e.metaKey) && e.key === 'n') {
        e.preventDefault();
        onCreateTask?.();
      }

      // Ctrl/Cmd + R to refresh tasks
      if ((e.ctrlKey || e.metaKey) && e.key === 'r') {
        e.preventDefault();
        onRefreshTasks?.();
      }
    };

    window.addEventListener('keydown', handleKeyDown);
    return () => {
      window.removeEventListener('keydown', handleKeyDown);
    };
  }, [onCreateTask, onRefreshTasks]);

  return null; // This component doesn't render anything, it just handles keyboard events
}