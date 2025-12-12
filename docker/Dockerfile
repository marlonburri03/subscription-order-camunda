# Custom Camunda Platform with Frontend Integration
# External Task Pattern: Camunda orchestrates, Azure Functions execute
# Use Camunda Tomcat 7.23.0 which includes REST API
FROM camunda/camunda-bpm-platform:tomcat-7.23.0

# Copy BPMN process definitions to /tmp (universally writable)
COPY processes/Subscription_Order_Process_Final.bpmn /tmp/Subscription_Order_Process_Final.bpmn

# Create frontend directory and copy files (run as root via USER switch)
USER root
RUN mkdir -p /camunda/webapps/frontend
COPY frontend/index.html /camunda/webapps/frontend/index.html
COPY frontend/config.js /camunda/webapps/frontend/config.js
COPY frontend/script.js /camunda/webapps/frontend/script.js

# Enable CORS for REST API via web-fragment
RUN mkdir -p /camunda/webapps/engine-rest/WEB-INF
COPY docker/camunda-cors-fragment.xml /camunda/webapps/engine-rest/WEB-INF/web-fragment.xml

# Copy deployment script
RUN mkdir -p /camunda-startup
COPY docker/camunda-startup.sh /camunda-startup/deploy-processes.sh
RUN chmod +x /camunda-startup/deploy-processes.sh

# Set proper ownership back to camunda user
RUN chown -R camunda:camunda /camunda/webapps /camunda-startup
USER camunda

# Expose Camunda port
EXPOSE 8080

# Start Camunda as main process; run BPMN deployment in background (matches local behavior)
# Main process remains Camunda; startup script waits for readiness then deploys.
CMD ["/bin/sh", "-lc", "/camunda-startup/deploy-processes.sh & exec /camunda/camunda.sh"]
