#!/bin/bash

# Development startup script for Async Task System

echo "Starting Async Task System in development mode..."

# Check if Redis is running
if ! pgrep -x "redis-server" > /dev/null; then
    echo "Starting Redis..."
    redis-server --daemonize yes
else
    echo "Redis is already running"
fi

# Start Celery worker in background
echo "Starting Celery worker..."
cd celery_server
celery -A worker worker --loglevel=info &
CELERY_PID=$!
cd ..

# Start FastAPI server
echo "Starting FastAPI server..."
cd api_server
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000 &
API_PID=$!
cd ..

echo "Services started:"
echo "- Redis: localhost:6379"
echo "- API Server: http://localhost:8000"
echo "- Celery Worker: Background process (PID: $CELERY_PID)"
echo "- API Server: Background process (PID: $API_PID)"

echo ""
echo "Press Ctrl+C to stop all services"

# Wait for interrupt
trap "echo 'Stopping services...'; kill $CELERY_PID $API_PID; exit" INT
wait
