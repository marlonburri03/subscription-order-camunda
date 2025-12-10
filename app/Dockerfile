# Azure Functions Python Runtime with External Task Worker
FROM mcr.microsoft.com/azure-functions/python:4-python3.11

# Set the working directory
WORKDIR /home/site/wwwroot

# Set environment variables
ENV AzureWebJobsScriptRoot=/home/site/wwwroot \
    AzureFunctionsVersion=4 \
    PYTHON_ENABLE_WORKER_EXTENSIONS=1 \
    SIMULATION_MODE=true

# Copy requirements first for better caching
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY function_app.py .
COPY host.json .

# Expose the port
EXPOSE 7071

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:7071/api/health || exit 1

# Start the Azure Functions runtime
CMD [ "func", "start", "--python" ]
