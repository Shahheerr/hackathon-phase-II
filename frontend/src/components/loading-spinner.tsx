// frontend/src/components/loading-spinner.tsx
export default function LoadingSpinner() {
  return (
    <div className="flex flex-col items-center justify-center space-y-3">
      <div className="relative">
        <div className="w-12 h-12 border-4 border-indigo-200 rounded-full"></div>
        <div className="absolute top-0 left-0 w-12 h-12 border-4 border-indigo-500 border-t-transparent rounded-full animate-spin"></div>
      </div>
      <span className="text-sm text-gray-500 animate-pulse">Loading...</span>
    </div>
  );
}
