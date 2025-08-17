#!/usr/bin/env python3
"""
Test script for Async Task System

This script demonstrates how to use the API endpoints to submit tasks and retrieve results.
"""

import requests
import time
import json
from typing import Dict, Any

# API base URL
API_BASE_URL = "http://localhost:8000"


def submit_task(task_data: Dict[str, Any]) -> str:
    """Submit a task and return the task ID"""
    url = f"{API_BASE_URL}/tasks/"
    payload = {
        "data": task_data,
        "description": "Test task"
    }
    
    response = requests.post(url, json=payload)
    response.raise_for_status()
    
    result = response.json()
    print(f"Task submitted: {result['task_id']}")
    return result['task_id']


def get_task_status(task_id: str) -> Dict[str, Any]:
    """Get the status of a task"""
    url = f"{API_BASE_URL}/tasks/{task_id}/status"
    response = requests.get(url)
    response.raise_for_status()
    
    return response.json()


def get_task_result(task_id: str) -> Dict[str, Any]:
    """Get the result of a completed task"""
    url = f"{API_BASE_URL}/tasks/{task_id}"
    response = requests.get(url)
    response.raise_for_status()
    
    return response.json()


def wait_for_task_completion(task_id: str, max_wait: int = 60) -> Dict[str, Any]:
    """Wait for a task to complete and return the result"""
    print(f"Waiting for task {task_id} to complete...")
    
    start_time = time.time()
    while time.time() - start_time < max_wait:
        status = get_task_status(task_id)
        print(f"Task status: {status['status']}")
        
        if status['status'] == 'completed':
            return get_task_result(task_id)
        elif status['status'] == 'failed':
            raise Exception(f"Task failed: {status.get('info', 'Unknown error')}")
        
        time.sleep(2)
    
    raise TimeoutError(f"Task {task_id} did not complete within {max_wait} seconds")


def main():
    """Main test function"""
    print("Testing Async Task System")
    print("=" * 50)
    
    # Test 1: Submit a simple task
    print("\n1. Submitting a simple task...")
    task_data = {
        "operation": "test",
        "parameters": {
            "message": "Hello, Async Task System!",
            "number": 42
        }
    }
    
    task_id = submit_task(task_data)
    print(f"\nTask submitted: {task_id}")
    
    # Test 2: Wait for completion and get result
    print("\n2. Waiting for task completion...")
    try:
        result = wait_for_task_completion(task_id)
        print(f"Task completed successfully!")
        print(f"Result: {json.dumps(result, indent=2)}")
    except Exception as e:
        print(f"Error: {e}")
    
    # Test 3: Submit multiple tasks
    print("\n3. Submitting multiple tasks...")
    task_ids = []
    for i in range(3):
        task_data = {
            "operation": f"batch_test_{i}",
            "parameters": {
                "index": i,
                "message": f"Batch task {i}"
            }
        }
        task_id = submit_task(task_data)
        task_ids.append(task_id)
    
    # Test 4: Check status of all tasks
    print("\n4. Checking status of all tasks...")
    for task_id in task_ids:
        status = get_task_status(task_id)
        print(f"Task {task_id}: {status['status']}")
    
    print("\nTest completed!")


if __name__ == "__main__":
    main()
