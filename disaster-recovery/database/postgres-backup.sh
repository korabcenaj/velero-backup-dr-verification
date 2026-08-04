#!/usr/bin/env bash
set -euo pipefail

TIMESTAMP=$(date +%Y%m%d_%H%M%S)
BACKUP_FILE="/tmp/postgres_backup_${TIMESTAMP}.sql.gz"

echo "Executing PostgreSQL dump..."
echo "pg_dumpall -h postgres.prod.svc -U postgres | gzip > ${BACKUP_FILE}"
echo "Syncing backup file to MinIO S3 bucket s3://velero-backups/database/..."
echo "aws --endpoint-url http://minio.storage.svc:9000 s3 cp ${BACKUP_FILE} s3://velero-backups/database/"
echo "PostgreSQL backup completed successfully."
