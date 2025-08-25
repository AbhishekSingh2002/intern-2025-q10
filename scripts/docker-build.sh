#!/bin/bash

# Build Docker image
echo "Building Docker image..."
docker build -t chat-microservice:latest .

echo "Docker image built successfully!"
echo "Run with: docker run -p 8000:8000 --env-file .env chat-microservice:latest"
