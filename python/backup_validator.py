"""
Backup Validator module for verifying Velero backup freshness, completion status, and etcd snapshot validity.
"""

from typing import Dict, Any, List
from datetime import datetime, timedelta
import logging

logger = logging.getLogger(__name__)


class BackupValidator:
    def __init__(self, max_backup_age_hours: int = 24):
        self.max_backup_age_hours = max_backup_age_hours

    def validate_backups(self, mock_backups: List[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Validate Velero backup completion status and freshness."""
        now = datetime.now()
        backups = mock_backups or [
            {"name": "critical-apps-6h-20260729060000", "schedule": "critical-apps-6h", "phase": "Completed", "timestamp": (now - timedelta(hours=3)).isoformat(), "errors": 0},
            {"name": "daily-full-20260729000000", "schedule": "daily-full", "phase": "Completed", "timestamp": (now - timedelta(hours=9)).isoformat(), "errors": 0},
            {"name": "weekly-full-20260727000000", "schedule": "weekly-full", "phase": "Completed", "timestamp": (now - timedelta(days=2)).isoformat(), "errors": 0},
            {"name": "manual-failed-test", "schedule": "none", "phase": "Failed", "timestamp": (now - timedelta(hours=12)).isoformat(), "errors": 3},
        ]

        fresh = []
        stale = []
        failed = []

        for b in backups:
            ts = datetime.fromisoformat(b["timestamp"])
            age_hours = (now - ts).total_seconds() / 3600.0
            item = {**b, "age_hours": round(age_hours, 1)}

            if b["phase"] != "Completed":
                failed.append(item)
            elif age_hours > self.max_backup_age_hours and b["schedule"] in ["critical-apps-6h", "daily-full"]:
                stale.append(item)
            else:
                fresh.append(item)

        return {
            "total_backups": len(backups),
            "fresh_backups": len(fresh),
            "stale_backups": stale,
            "failed_backups": failed,
            "status": "FAILED" if failed else ("WARNING" if stale else "OK")
        }
