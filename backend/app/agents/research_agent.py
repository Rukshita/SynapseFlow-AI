
from app.services.llm_service import generate_response


class ResearchAgent:
    """
    Research agent that identifies and summarizes relevant information.
    """

    def run(self, task: str) -> str:
        prompt = f"""
You are the Research Agent in AgentFlow AI.

Your responsibility is to prepare a research summary for the
following task.

Task:
{task}

Instructions:
1. Identify the important research areas.
2. Explain the key concepts.
3. Organize the findings into clear sections.
4. Identify important facts and potential information gaps.
5. Do not invent statistics, sources, or references.

Return a structured research summary.
"""

        return generate_response(prompt)
