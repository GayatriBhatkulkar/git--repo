FROM python:3.11-slim

# Set a working directory
WORKDIR /app

# Install build dependencies (if any) and cleanup
RUN apt-get update \
    && apt-get install -y --no-install-recommends build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copy only requirements first for better caching
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application
COPY . /app

# Create a non-root user and use it
RUN useradd -m appuser && chown -R appuser /app
USER appuser

# Expose the default port used by gunicorn in this project
EXPOSE 8000

# Default environment variables
ENV PORT=8000

# Run with gunicorn (4 workers)
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:8000", "app:app"]

