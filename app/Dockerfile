# Azure Functions Python Worker with Camunda External Task
FROM mcr.microsoft.com/azure-functions/python:4-python3.11

# Set the working directory
ENV AzureWebJobsScriptRoot=/home/site/wwwroot \
    AzureFunctionsJobHost__Logging__Console__IsEnabled=true \
    PYTHONUNBUFFERED=1

# Copy requirements and install dependencies
COPY requirements.txt /home/site/wwwroot/
RUN cd /home/site/wwwroot && \
    pip install --no-cache-dir -r requirements.txt

# Copy application code and modules
COPY function_app.py /home/site/wwwroot/
COPY config.py /home/site/wwwroot/
COPY utils.py /home/site/wwwroot/
COPY services/ /home/site/wwwroot/services/
COPY host.json /home/site/wwwroot/

# Expose port for Azure Functions (host listens on 80)
EXPOSE 80
