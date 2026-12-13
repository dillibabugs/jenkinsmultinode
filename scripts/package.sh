#!/usr/bin/env bash
set -euo pipefail

VERSION="${1:-1.0.0}"
DIST_DIR="dist"
ARCHIVE_NAME="order-processor-${VERSION}.tar.gz"

echo "=== [Package] Creating release bundle: ${ARCHIVE_NAME} ==="
rm -rf "${DIST_DIR}"
mkdir -p "${DIST_DIR}"

tar -czf "${DIST_DIR}/${ARCHIVE_NAME}" app/ scripts/ README.md 2>/dev/null || tar -czf "${DIST_DIR}/${ARCHIVE_NAME}" app/ scripts/
sha256sum "${DIST_DIR}/${ARCHIVE_NAME}" > "${DIST_DIR}/${ARCHIVE_NAME}.sha256"

echo "=== [Package] Created ${DIST_DIR}/${ARCHIVE_NAME} ==="
cat "${DIST_DIR}/${ARCHIVE_NAME}.sha256"
