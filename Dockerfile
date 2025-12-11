# Custom Camunda Platform with Frontend Integration
# External Task Pattern: Camunda orchestrates, Azure Functions execute
FROM camunda/camunda-bpm-platform:7.23.0

# Copy BPMN process (Final version with integrated form)
COPY processes/Subscription_Order_Process_Final.bpmn /camunda/configuration/resources/

# Copy Frontend to Camunda webapps for public access
COPY frontend/ /camunda/webapps/frontend/

# Enable CORS for REST API via web-fragment (non-invasive, merges with original web.xml)
# Servlet 3.0+ automatically merges web-fragment.xml with web.xml
# This allows CORS headers without replacing the original Camunda REST servlet config
COPY camunda-cors-fragment.xml /camunda/webapps/engine-rest/WEB-INF/web-fragment.xml

# Expose Camunda port
EXPOSE 8080

# Start Camunda (uses default entrypoint)
