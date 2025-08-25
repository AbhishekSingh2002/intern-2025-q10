#!/bin/bash

# Run Docker container
echo "Starting chat microservice container..."
docker run -d \
  --name chat-microservice \
  -p 8000:8000 \
  --env-file .env \
  -v $(pwd)/data:/data \
  --restart unless-stopped \
  chat-microservice:latest

echo "Container started! Access at http://localhost:8000"
echo "View logs with: docker logs chat-microservice"
echo "Stop with: docker stop chat-microservice"
