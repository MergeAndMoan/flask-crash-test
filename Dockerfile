FROM python:3.10-slim

# Set working directory
WORKDIR /app

# Copy requirements first (for Docker layer caching)
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY app.py .

# Create a non-root user for running the app
RUN useradd -m appuser
USER appuser

# Expose Flask default port
EXPOSE 5000

# Dockerfile CMD
CMD ["python", "app.py"]

