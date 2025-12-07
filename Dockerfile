# Custom Camunda Platform with integrated Frontend
FROM camunda/camunda-bpm-platform:latest

# Copy frontend files to Camunda's webapps directory
# This makes the frontend available at http://<camunda-url>:8080/order-portal/
COPY frontend/ /camunda/webapps/order-portal/

# Expose Camunda port
EXPOSE 8080

# Start Camunda (uses default entrypoint)
