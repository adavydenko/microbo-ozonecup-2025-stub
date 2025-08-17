"""
Celery Worker Configuration
"""

import sys
from pathlib import Path

# Add the parent directory to Python path to import shared config
sys.path.append(str(Path(__file__).parent.parent))

from celery import Celery
from shared.config import CELERY_BROKER_URL, CELERY_RESULT_BACKEND

# Create Celery app
app = Celery(
    'async_task_system',
    broker=CELERY_BROKER_URL,
    backend=CELERY_RESULT_BACKEND,
    include=['celery_server.tasks']
)

# Celery configuration
app.conf.update(
    task_serializer='json',
    accept_content=['json'],
    result_serializer='json',
    timezone='UTC',
    enable_utc=True,
    task_track_started=True,
    task_time_limit=300,  # 5 minutes
    task_soft_time_limit=240,  # 4 minutes
)

if __name__ == '__main__':
    app.start()
