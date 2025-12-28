# use official Camunda BPM Platform image as base
FROM camunda/camunda-bpm-platform:tomcat-7.23.0

# copy BPMN process definition to /tmp for deployment on startup
COPY processes/Subscription_Order_Process_Final.bpmn /tmp/Subscription_Order_Process_Final.bpmn

# copy frontend files to Camunda webapps directory
USER root
RUN mkdir -p /camunda/webapps/frontend
COPY frontend/index.html /camunda/webapps/frontend/index.html
COPY frontend/config.js /camunda/webapps/frontend/config.js
COPY frontend/script.js /camunda/webapps/frontend/script.js

# enable CORS for engine-rest
RUN mkdir -p /camunda/webapps/engine-rest/WEB-INF
COPY docker/camunda-cors-fragment.xml /camunda/webapps/engine-rest/WEB-INF/web-fragment.xml

# add startup script to deploy BPMN process after Camunda is ready
RUN mkdir -p /camunda-startup
COPY docker/camunda-startup.sh /camunda-startup/camunda-startup.sh
RUN chmod +x /camunda-startup/camunda-startup.sh

# set ownership to camunda user for webapps and startup script
RUN chown -R camunda:camunda /camunda/webapps /camunda-startup
USER camunda

# expose Camunda default port
EXPOSE 8080

# run startup script in background and then start Camunda
CMD ["/bin/sh", "-lc", "/camunda-startup/camunda-startup.sh & exec /camunda/camunda.sh"]