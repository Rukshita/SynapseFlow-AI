
from app.services.llm_service import generate_response


class WriterAgent:
    """
    Creates structured reports using research and analysis.
    """

    def run(self, task: str, research: str, analysis: str) -> str:
        prompt = f"""
You are the Writer Agent in AgentFlow AI.

Your responsibility is to create a professional report.

Original Task:
{task}

Research Findings:
{research}

Analysis:
{analysis}

Instructions:
1. Create a clear and informative title.
2. Write an executive summary.
3. Organize the report into logical sections.
4. Include important research findings.
5. Present the analysis and insights.
6. Include challenges and recommendations.
7. Add a conclusion.
8. Do not invent facts, statistics, or references.

Use professional language and Markdown formatting.

Return the complete report.
"""

        return generate_response(prompt)
