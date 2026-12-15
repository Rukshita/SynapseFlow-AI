
from typing import TypedDict


class WorkflowState(TypedDict, total=False):
    task_id: str
    task: str
    research: str
    analysis: str
    report: str
    review: str
    status: str
    error: str


class OrchestratorAgent:
    """
    Coordinates the specialist agents in AgentFlow AI.
    """

    def plan_task(self, task: str) -> dict:
        """
        Creates a basic execution plan for a submitted task.
        """

        return {
            "task": task,
            "steps": [
                "Research relevant information",
                "Analyze the collected information",
                "Write a structured report",
                "Review the final report",
            ],
        }

    def initialize_workflow(self, task_id: str, task: str) -> WorkflowState:
        """
        Initializes the shared state for the workflow.
        """

        return {
            "task_id": task_id,
            "task": task,
            "research": "",
            "analysis": "",
            "report": "",
            "review": "",
            "status": "pending",
            "error": "",
        }
