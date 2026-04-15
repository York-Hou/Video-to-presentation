FROM python:3.10-slim

# Install system dependencies for OpenCV
RUN apt-get update && apt-get install -y \
    libgl1-mesa-glx \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Copy dependency file
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy project files
COPY . .

# Set Python Path
ENV PYTHONPATH=/app

EXPOSE 8000

# Run API by default
CMD ["uvicorn", "source_code.api:app", "--host", "0.0.0.0", "--port", "8000"]