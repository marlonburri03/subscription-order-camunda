# External Task Worker for Camunda
FROM python:3.11-slim

# Set the working directory
WORKDIR /app

# Set environment variables
ENV PYTHONUNBUFFERED=1 \
    SIMULATION_MODE=true

# Copy requirements first for better caching
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code and modules
COPY function_app.py .
COPY config.py .
COPY utils.py .
COPY services/ ./services/

# Expose port (if needed for monitoring)
EXPOSE 7071

# Start the External Task Worker directly
CMD [ "python", "function_app.py" ]
