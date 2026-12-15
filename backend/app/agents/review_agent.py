
from app.services.llm_service import generate_response


class ReviewAgent:
    """
    Reviews generated reports for quality and completeness.
    """

    MAX_REVISION_ATTEMPTS = 2

    def run(self, task: str, report: str) -> str:
        prompt = f"""
You are the Review Agent in AgentFlow AI.

Your responsibility is to review the final report.

Original Task:
{task}

Generated Report:
{report}

Evaluate the report based on:

1. Relevance to the original task.
2. Accuracy and consistency of information.
3. Clarity and readability.
4. Completeness of important sections.
5. Unsupported claims or invented statistics.
6. Quality of recommendations and conclusion.

Return your review using this structure:

REVIEW STATUS: APPROVED or NEEDS REVISION

QUALITY SCORE: Score out of 10

STRENGTHS:
List the strengths.

ISSUES:
List any problems found.

SUGGESTED IMPROVEMENTS:
List specific improvements.

Do not approve a report containing significant unsupported claims.
"""

        return generate_response(prompt)
