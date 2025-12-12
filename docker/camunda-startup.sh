#!/bin/bash
set -euo pipefail

# Configurable base URL for Camunda REST (defaults to localhost)
CAMUNDA_BASE_URL=${CAMUNDA_BASE_URL:-http://localhost:8080}

# Wait for Camunda to start
echo "Waiting for Camunda to be ready at ${CAMUNDA_BASE_URL}..."
max_attempts=${CAMUNDA_READY_ATTEMPTS:-90}
sleep_seconds=${CAMUNDA_READY_SLEEP:-3}
attempt=0

while [ $attempt -lt $max_attempts ]; do
  status_code=$(curl -s -o /dev/null -w "%{http_code}" "${CAMUNDA_BASE_URL}/engine-rest/version" || echo "000")
  if [ "$status_code" = "200" ]; then
    echo "✓ Camunda is ready!"
    break
  fi
  attempt=$((attempt + 1))
  echo "  Attempt $attempt/$max_attempts... (HTTP $status_code)"
  sleep "$sleep_seconds"
done

if [ $attempt -eq $max_attempts ]; then
  echo "✗ Camunda failed to become ready after $((max_attempts * sleep_seconds)) seconds"
  echo "Last status code: $status_code"
  exit 1
fi

# Deploy BPMN processes via REST API
echo "Deploying BPMN processes..."
deployed=0

# Look for BPMN files in /tmp (where they were copied during Docker build)
shopt -s nullglob
for bpmn_file in /tmp/*.bpmn; do
  echo "  → Deploying $(basename "$bpmn_file")..."
  response=$(curl -s -X POST \
    -F "deployment-name=ProcessDeployment" \
    -F "deploy-changed-only=true" \
    -F "deployment-source=ContainerStartup" \
    -F "data=@$bpmn_file" \
    "${CAMUNDA_BASE_URL}/engine-rest/deployment/create")

  if echo "$response" | grep -q '"id"'; then
    echo "  ✓ Deployment successful"
    deployed=$((deployed + 1))
  else
    echo "  ✗ Deployment failed: $response"
    # Do not exit hard: allow container to run even if deployment fails (e.g., already deployed)
  fi
done

if [ $deployed -eq 0 ]; then
  echo "⚠️  No BPMN files found in /tmp or no new deployments created"
fi

echo "✓ BPMN deployment step finished (new deployments: $deployed)"
echo "Camunda REST: ${CAMUNDA_BASE_URL}/engine-rest/"
