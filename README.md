# Async Task System

Here is a stub for hack – a distributed task processing system with Python library, Celery server (+ Redis), and FastAPI as a frontend.

## Architecture

The system consists of three main components:

1. **Python Library** (`task_lib/`) - Core processing logic
2. **Celery Server** (`celery_server/`) - Background task processing
3. **FastAPI App** (`api_server/`) - Web API frontend

## Data Flow

1. **Task Submission**: API receives task → sends to Celery → Celery runs worker async → worker calls Python lib → Python lib produces result and stores on disk
2. **Get Result**: API receives get request → looks for results on disk → returns to user if exists

## Project Structure

```
async-task-system/
├── task_lib/             # Python Scheduling library
├── celery_server/        # Celery server for background tasks
├── api_server/           # FastAPI application (user frontend to the system)
├── shared/               # Shared utilities and configurations
├── docker-compose.yml    # Docker orchestration
├── requirements.txt      # Python dependencies
└── README.md            # This file
```

## Quick Start

### Using Docker (Recommended)

```bash
# Build and start all services
docker-compose up --build

# The API will be available at http://localhost:8000
# Celery worker will be running in the background
```

### Manual Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Start Celery server:
   ```bash
   # make sure Redis is running, prior to run celery
   cd celery_server
   celery -A worker worker --loglevel=info
   ```

3. Start FastAPI server:
   ```bash
   cd api_server
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

## API Endpoints

- `POST /tasks/` - Submit a new task
- `GET /tasks/{task_id}` - Get task result
- `GET /tasks/{task_id}/status` - Get task status

## Development

- The Python library in `task_lib/` is currently empty and ready for your implementation
- Celery tasks are defined in `celery_server/tasks.py`
- API endpoints are defined in `api_server/main.py`
- Shared configurations are in `shared/config.py`
