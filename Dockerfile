# Custom Camunda Platform with Frontend Integration
# External Task Pattern: Camunda orchestrates, Azure Functions execute
# Use Camunda Tomcat 7.23.0 which includes REST API
FROM camunda/camunda-bpm-platform:tomcat-7.23.0

# Copy BPMN process definitions to a directory we can deploy from
RUN mkdir -p /bpmn-deployments
COPY processes/Subscription_Order_Process_Final.bpmn /bpmn-deployments/

# Copy Frontend files individually to Camunda webapps for public access
RUN mkdir -p /camunda/webapps/frontend
COPY frontend/index.html /camunda/webapps/frontend/index.html
COPY frontend/config.js /camunda/webapps/frontend/config.js
COPY frontend/script.js /camunda/webapps/frontend/script.js
COPY frontend/staticwebapp.config.json /camunda/webapps/frontend/staticwebapp.config.json

# Enable CORS for REST API via web-fragment (non-invasive, merges with original web.xml)
# Servlet 3.0+ automatically merges web-fragment.xml with web.xml
# This allows CORS headers without replacing the original Camunda REST servlet config
RUN mkdir -p /camunda/webapps/engine-rest/WEB-INF
COPY camunda-cors-fragment.xml /camunda/webapps/engine-rest/WEB-INF/web-fragment.xml

# Copy deployment script
RUN mkdir -p /camunda-startup
COPY camunda-startup.sh /camunda-startup/deploy-processes.sh
RUN chmod +x /camunda-startup/deploy-processes.sh

# Expose Camunda port
EXPOSE 8080

# Start Camunda with deployment hook
# Start Tomcat in background, wait for it to be ready, deploy BPMN, then keep Tomcat running
CMD ["/bin/sh", "-c", "catalina.sh run &>/dev/null & /camunda-startup/deploy-processes.sh; wait"]
