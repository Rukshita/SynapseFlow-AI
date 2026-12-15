
from app.services.llm_service import generate_response


class AnalysisAgent:
    """
    Analyzes research findings and extracts meaningful insights.
    """

    def run(self, task: str, research: str) -> str:
        prompt = f"""
You are the Analysis Agent in AgentFlow AI.

Your responsibility is to analyze research findings
and extract useful insights.

Original Task:
{task}

Research Findings:
{research}

Instructions:
1. Identify the most important findings.
2. Highlight patterns and relationships.
3. Identify opportunities and challenges.
4. Explain the implications of the findings.
5. Identify limitations or missing information.
6. Do not invent facts or statistics.

Return a structured analysis with clear headings.
"""

        return generate_response(prompt)
