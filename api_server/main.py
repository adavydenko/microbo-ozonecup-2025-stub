"""
FastAPI Application - Web API Frontend

This module provides the REST API endpoints for task submission and result retrieval.
"""

import sys
from pathlib import Path
from typing import Dict, Any, Optional
import uuid

# Add the parent directory to Python path to import shared config
sys.path.append(str(Path(__file__).parent.parent))

from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from celery.result import AsyncResult

from shared.config import RESULTS_DIR
from celery_server.tasks import process_task_async, get_task_result_async

# Create FastAPI app
app = FastAPI(
    title="Async Task System API",
    description="A distributed task processing system with Python library, Celery server, and FastAPI frontend",
    version="1.0.0"
)


# Pydantic models for request/response
class TaskRequest(BaseModel):
    """Request model for task submission"""
    data: Dict[str, Any]
    description: Optional[str] = None


class TaskResponse(BaseModel):
    """Response model for task submission"""
    task_id: str
    status: str
    message: str


class TaskResult(BaseModel):
    """Response model for task result"""
    task_id: str
    status: str
    result: Optional[Dict[str, Any]] = None
    error: Optional[str] = None


@app.get("/")
async def root():
    """Root endpoint"""
    return {"message": "Async Task System API", "version": "1.0.0"}


@app.post("/tasks/", response_model=TaskResponse)
async def submit_task(task_request: TaskRequest):
    """
    Submit a new task for processing.
    
    The task will be sent to Celery for asynchronous processing.
    """
    # Generate unique task ID
    task_id = str(uuid.uuid4())
    
    try:
        # Submit task to Celery
        celery_task = process_task_async.delay(task_request.data, task_id)
        
        return TaskResponse(
            task_id=task_id,
            status="submitted",
            message=f"Task submitted successfully. Task ID: {task_id}"
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to submit task: {str(e)}")


@app.get("/tasks/{task_id}", response_model=TaskResult)
async def get_task_result(task_id: str):
    """
    Get the result of a completed task.
    
    This endpoint checks if the result exists on disk and returns it.
    """
    try:
        # Check if result exists on disk
        result = get_task_result_async.delay(task_id).get()
        
        if result is None:
            # Check if task is still running
            celery_task = AsyncResult(task_id, app=process_task_async.app)
            
            if celery_task.state == 'PENDING':
                return TaskResult(
                    task_id=task_id,
                    status="pending",
                    result=None
                )
            elif celery_task.state == 'STARTED':
                return TaskResult(
                    task_id=task_id,
                    status="processing",
                    result=None
                )
            elif celery_task.state == 'FAILURE':
                return TaskResult(
                    task_id=task_id,
                    status="failed",
                    result=None,
                    error=str(celery_task.info)
                )
            else:
                return TaskResult(
                    task_id=task_id,
                    status="not_found",
                    result=None
                )
        
        return TaskResult(
            task_id=task_id,
            status="completed",
            result=result
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get task result: {str(e)}")


@app.get("/tasks/{task_id}/status")
async def get_task_status(task_id: str):
    """
    Get the current status of a task.
    """
    try:
        # Check if result exists on disk first
        result = get_task_result_async.delay(task_id).get()
        
        if result is not None:
            return {"task_id": task_id, "status": "completed"}
        
        # Check Celery task status
        celery_task = AsyncResult(task_id, app=process_task_async.app)
        
        return {
            "task_id": task_id,
            "status": celery_task.state,
            "info": str(celery_task.info) if celery_task.info else None
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get task status: {str(e)}")


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "async-task-system-api"}


if __name__ == "__main__":
    import uvicorn
    from shared.config import API_HOST, API_PORT
    
    uvicorn.run(app, host=API_HOST, port=API_PORT)
