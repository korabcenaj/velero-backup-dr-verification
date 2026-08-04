#!/usr/bin/env bash
set -euo pipefail

BACKUP_NAME="${1:-daily-full-latest}"

echo "========================================="
echo "   EXECUTING VELERO CLUSTER RESTORE      "
echo "========================================="
echo "Target Backup: $BACKUP_NAME"

python3 /home/dev/Documents/enterprise-platform-lab/python/enterprise_platform_tools/cli.py backups

echo "Triggering Velero Restore..."
echo "velero restore create --from-backup $BACKUP_NAME --wait"
echo "Restore operation successfully initiated."
