"""
System status service to track health metrics and application status.
"""
from datetime import datetime, timezone
from typing import Dict, Any
import psutil
import os


class SystemStatusService:
    """
    Service class for tracking system health metrics and application status.
    """

    def __init__(self):
        """
        Initialize the system status service.
        """
        self.start_time = datetime.now(timezone.utc)

    def get_system_health(self) -> Dict[str, Any]:
        """
        Get comprehensive system health metrics.

        Returns:
            Dictionary containing system health metrics
        """
        # Calculate uptime
        current_time = datetime.now(timezone.utc)
        uptime = current_time - self.start_time

        # Get memory usage
        memory = psutil.virtual_memory()

        # Get CPU usage
        cpu_percent = psutil.cpu_percent(interval=1)

        # Get disk usage
        disk_usage = psutil.disk_usage('/')

        # Get process info
        process = psutil.Process(os.getpid())
        process_memory = process.memory_info().rss / 1024 / 1024  # MB

        return {
            "status": "healthy",
            "timestamp": current_time.isoformat(),
            "uptime_seconds": int(uptime.total_seconds()),
            "system_metrics": {
                "cpu_percent": cpu_percent,
                "memory_percent": memory.percent,
                "memory_available_mb": round(memory.available / 1024 / 1024, 2),
                "disk_percent": disk_usage.percent,
                "process_memory_mb": round(process_memory, 2),
            },
            "service": "todo-api"
        }

    def get_basic_health(self) -> Dict[str, str]:
        """
        Get basic health status without detailed metrics.

        Returns:
            Dictionary containing basic health status
        """
        current_time = datetime.now(timezone.utc)
        uptime = current_time - self.start_time

        return {
            "status": "healthy",
            "timestamp": current_time.isoformat(),
            "uptime_seconds": int(uptime.total_seconds()),
            "service": "todo-api"
        }

    def is_healthy(self) -> bool:
        """
        Check if the system is healthy based on thresholds.

        Returns:
            Boolean indicating if system is healthy
        """
        try:
            metrics = self.get_system_health()

            # Check if memory usage is too high (>90%)
            if metrics["system_metrics"]["memory_percent"] > 90:
                return False

            # Check if disk usage is too high (>95%)
            if metrics["system_metrics"]["disk_percent"] > 95:
                return False

            return True
        except Exception:
            # If we can't get metrics, assume unhealthy
            return False


# Create a singleton instance of the system status service
system_status_service = SystemStatusService()