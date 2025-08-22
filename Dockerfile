FROM python:3.12-bullseye

# Install system dependencies
RUN apt-get update && apt-get install -y \
    git \
    wget \
    curl \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Install Playwright and browsers
RUN playwright install chrome
RUN playwright install-deps

# Copy application code
COPY . .

# Expose port
EXPOSE 8100

# Run the application
CMD ["python", "start.py"]