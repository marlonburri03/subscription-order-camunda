#!/bin/bash
set -e

# Wait for Camunda to start
echo "Waiting for Camunda to be ready..."
max_attempts=60
attempt=0

while [ $attempt -lt $max_attempts ]; do
  if curl -s http://localhost:8080/engine-rest/version > /dev/null 2>&1; then
    echo "✓ Camunda is ready!"
    break
  fi
  attempt=$((attempt + 1))
  echo "  Attempt $attempt/$max_attempts..."
  sleep 2
done

if [ $attempt -eq $max_attempts ]; then
  echo "✗ Camunda failed to start after $((max_attempts * 2)) seconds"
  exit 1
fi

# Deploy BPMN processes via REST API
echo "Deploying BPMN processes..."
deployed=0
# Look for BPMN files in /tmp (where they were copied during Docker build)
for bpmn_file in /tmp/*.bpmn; do
  if [ -f "$bpmn_file" ]; then
    echo "  → Deploying $(basename "$bpmn_file")..."
    response=$(curl -s -X POST \
      -F "deployment-name=ProcessDeployment" \
      -F "data=@$bpmn_file" \
      http://localhost:8080/engine-rest/deployment/create)
    
    if echo "$response" | grep -q "id"; then
      echo "  ✓ Deployment successful"
      deployed=$((deployed + 1))
    else
      echo "  ✗ Deployment failed: $response"
      exit 1
    fi
  fi
done

if [ $deployed -eq 0 ]; then
  echo "✗ No BPMN files deployed"
  exit 1
fi

echo "✓ BPMN deployment complete! ($deployed process(es) deployed)"
echo "Camunda is ready at http://localhost:8080"
