import os
from pathlib import Path

# Base directory
BASE_DIR = Path(__file__).parent.parent

# Redis configuration
REDIS_HOST = os.getenv("REDIS_HOST", "localhost")
REDIS_PORT = int(os.getenv("REDIS_PORT", 6379))
REDIS_DB = int(os.getenv("REDIS_DB", 0))

# Celery configuration
CELERY_BROKER_URL = f"redis://{REDIS_HOST}:{REDIS_PORT}/{REDIS_DB}"
CELERY_RESULT_BACKEND = f"redis://{REDIS_HOST}:{REDIS_PORT}/{REDIS_DB}"

# Task results storage
RESULTS_DIR = BASE_DIR / ".results"
RESULTS_DIR.mkdir(exist_ok=True)

# API configuration
API_HOST = os.getenv("API_HOST", "0.0.0.0")
API_PORT = int(os.getenv("API_PORT", 8000))

# Task configuration
TASK_TIMEOUT = int(os.getenv("TASK_TIMEOUT", 300))  # 5 minutes
