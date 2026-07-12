#!/usr/bin/env bash
# ─────────────────────────────────────────────────────────────
# Atalaya backup script — PostgreSQL dump + encrypt + upload
# Requires: pg_dump, gpg, awscli (or s3cmd)
# ─────────────────────────────────────────────────────────────
set -euo pipefail

BACKUP_DIR="${BACKUP_DIR:-/var/atalaya/backups}"
DB_URL="${DATABASE_URL:-postgresql://atalaya:CHANGE_ME@localhost:5432/atalaya_db}"
GPG_RECIPIENT="${GPG_RECIPIENT:-}"
S3_ENDPOINT="${BACKUP_S3_ENDPOINT:-}"
S3_BUCKET="${BACKUP_S3_BUCKET:-}"
S3_ACCESS_KEY="${BACKUP_S3_ACCESS_KEY:-}"
S3_SECRET_KEY="${BACKUP_S3_SECRET_KEY:-}"
RETENTION_DAYS="${BACKUP_RETENTION_DAYS:-90}"
TIMESTAMP="$(date +%Y%m%d_%H%M%S)"
FILENAME="atalaya_db_${TIMESTAMP}.sql"
ENCRYPTED="${FILENAME}.gpg"

mkdir -p "$BACKUP_DIR"

# 1. Dump
pg_dump "$DB_URL" --no-owner --no-acl -f "${BACKUP_DIR}/${FILENAME}"
echo "✅ Dump: ${BACKUP_DIR}/${FILENAME} ($(stat -c%s "${BACKUP_DIR}/${FILENAME}") bytes)"

# 2. Encrypt
if [ -n "$GPG_RECIPIENT" ]; then
  gpg --yes --batch --recipient "$GPG_RECIPIENT" --encrypt \
    --output "${BACKUP_DIR}/${ENCRYPTED}" "${BACKUP_DIR}/${FILENAME}"
  rm -f "${BACKUP_DIR}/${FILENAME}"
  echo "✅ Encrypted: ${BACKUP_DIR}/${ENCRYPTED}"
  BACKUP_FILE="${BACKUP_DIR}/${ENCRYPTED}"
else
  echo "⚠️  GPG_RECIPIENT not set — skipping encryption"
  BACKUP_FILE="${BACKUP_DIR}/${FILENAME}"
fi

# 3. Upload to S3
if [ -n "$S3_ENDPOINT" ] && [ -n "$S3_BUCKET" ]; then
  export AWS_ACCESS_KEY_ID="$S3_ACCESS_KEY"
  export AWS_SECRET_ACCESS_KEY="$S3_SECRET_KEY"
  aws --endpoint-url "$S3_ENDPOINT" s3 cp "$BACKUP_FILE" "s3://${S3_BUCKET}/db/"
  echo "✅ Uploaded to s3://${S3_BUCKET}/db/${BACKUP_FILE##*/}"
fi

# 4. Rotate old backups
find "$BACKUP_DIR" -name "atalaya_db_*.sql*" -mtime +${RETENTION_DAYS} -delete
echo "✅ Old backups (>${RETENTION_DAYS}d) cleaned up"
