#!/usr/bin/env bash
set -euo pipefail

ENV_NAME="${1:?Usage: deploy.sh <sandbox|dev|stage|prod1|prod2> [region]}"
REGION="${2:-default}"
ARCHIVE_FILE=$(ls dist/order-processor-*.tar.gz | head -n 1)
DEPLOY_ROOT="/tmp/jenkins-deployments/${ENV_NAME}"

echo "=== [Deploy] Host: $(hostname) | Env: ${ENV_NAME} \vert{} Region:${REGION} ==="
sha256sum -c "${ARCHIVE_FILE}.sha256"

mkdir -p "${DEPLOY_ROOT}/current"
tar -xzf "${ARCHIVE_FILE}" -C "${DEPLOY_ROOT}/current"

PYTHONPATH="${DEPLOY_ROOT}/current" python3 "${DEPLOY_ROOT}/current/app/service.py" "${ENV_NAME}" "${REGION}" > "${DEPLOY_ROOT}/current/health.json"
echo "=== [Deploy] Verification Output ==="
cat "${DEPLOY_ROOT}/current/health.json"
