# Custom Camunda Platform with Frontend Integration
# External Task Pattern: Camunda orchestrates, Azure Functions execute
FROM camunda/camunda-bpm-platform:7.23.0

# Copy BPMN process (Final version with integrated form)
COPY processes/Subscription_Order_Process_Final.bpmn /camunda/configuration/resources/

# Copy Frontend to Camunda webapps for public access
COPY frontend/ /camunda/webapps/frontend/

# Enable CORS for REST API (Frontend access)
# Note: camunda-cors-config.xml is a complete web.xml with CORS filter configuration
# It includes all necessary Camunda settings plus CORS support
COPY camunda-cors-config.xml /camunda/webapps/engine-rest/WEB-INF/web.xml

# Expose Camunda port
EXPOSE 8080

# Start Camunda (uses default entrypoint)
