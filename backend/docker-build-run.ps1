# Docker Build and Run Script for Windows (PowerShell)

# 1. Build the Docker image
Write-Host "Building Docker image: todo-backend..." -ForegroundColor Cyan
docker build -t todo-backend .

# 2. Run the Docker container
# Note: We pass --env-file .env to use local environment variables
Write-Host "Starting container on http://localhost:7860..." -ForegroundColor Green
docker run -p 7860:7860 --env-file .env todo-backend
