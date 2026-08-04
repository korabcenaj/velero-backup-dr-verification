# Automated Backup & Disaster Recovery Verification Pipeline

Automated backup and restore verification pipeline built with Velero schedules, custom Python validation tools, and CI-tested recovery runbooks.

## Key Capabilities
- **Velero Schedules**: `critical-apps-6h` (every 6 hours for critical stateful workloads) and `daily-full` (daily cluster snapshot).
- **Automated Verification**: `backup_validator.py` checks backup completion and age, blocking downstream apply operations if backups are stale or failed.
- **RTO & RPO Measurement**: Tested restore into isolated sandbox namespace (`dr-test-sandbox`), achieving an 11m 42s RTO (< 15m SLA) and 18m RPO (< 1h SLA).
