#!/bin/bash
set -e

# Wait for Camunda to start
echo "Waiting for Camunda to be ready..."
for i in {1..30}; do
  if curl -s http://localhost:8080/engine-rest/version > /dev/null 2>&1; then
    echo "✓ Camunda is ready!"
    break
  fi
  echo "  Attempt $i/30..."
  sleep 2
done

# Deploy BPMN processes via REST API
echo "Deploying BPMN processes..."
for bpmn_file in /bpmn-deployments/*.bpmn; do
  if [ -f "$bpmn_file" ]; then
    echo "  → Deploying $(basename "$bpmn_file")..."
    curl -X POST -F "deployment-name=ProcessDeployment" -F "data=@$bpmn_file" \
      http://localhost:8080/engine-rest/deployment/create || echo "  Warning: Deployment may have failed"
  fi
done

echo "✓ BPMN deployment complete!"
