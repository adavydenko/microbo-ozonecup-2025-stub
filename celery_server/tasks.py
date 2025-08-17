"""
Celery Tasks

This module defines the background tasks that will be executed by Celery workers.
"""

import sys
from pathlib import Path
from typing import Dict, Any

# Add the parent directory to Python path to import shared config and task_lib
sys.path.append(str(Path(__file__).parent.parent))

from celery_server.worker import app
from shared.config import RESULTS_DIR
from task_lib.processor import process_task, get_task_result


@app.task(bind=True)
def process_task_async(self, task_data: Dict[str, Any], task_id: str) -> Dict[str, Any]:
    """
    Asynchronous task that processes the given task data.
    
    Args:
        task_data: The task data to process
        task_id: Unique identifier for the task
        
    Returns:
        Dictionary containing the processing result
    """
    try:
        # Update task state to started
        self.update_state(state='STARTED')
        
        # Process the task using the task library
        result = process_task(task_data, task_id, RESULTS_DIR)
        
        # Update task state to success
        self.update_state(state='SUCCESS')
        
        return result
        
    except Exception as exc:
        # Update task state to failure
        self.update_state(state='FAILURE', meta={'exc': str(exc)})
        raise


@app.task
def get_task_result_async(task_id: str) -> Dict[str, Any]:
    """
    Asynchronous task that retrieves a task result from disk.
    
    Args:
        task_id: Unique identifier for the task
        
    Returns:
        Dictionary containing the task result or None if not found
    """
    return get_task_result(task_id, RESULTS_DIR)
