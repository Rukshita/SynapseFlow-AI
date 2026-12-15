from uuid import uuid4

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.graph.workflow import run_workflow

router = APIRouter(prefix="/api", tags=["Workflows"])


class TaskRequest(BaseModel):
    task: str


@router.post("/tasks")
def create_task(request: TaskRequest):
    task = request.task.strip()

    if not task:
        raise HTTPException(
            status_code=400,
            detail="Task description cannot be empty",
        )

    task_id = str(uuid4())

    try:
        result = run_workflow(task=task, task_id=task_id)

        return {
            "status": "success",
            "message": "Workflow executed successfully",
            "task_id": task_id,
            "task": task,
            "workflow_status": result.get("status", "unknown"),
            "research": result.get("research", ""),
            "analysis": result.get("analysis", ""),
            "report": result.get("report", ""),
            "review": result.get("review", ""),
        }

    except Exception as error:
        print(f"Workflow execution failed: {error}")

        raise HTTPException(
            status_code=500,
            detail="Workflow execution failed. Please check the backend logs.",
        ) from error