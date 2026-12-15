from typing import TypedDict
from langgraph.graph import StateGraph, START, END

from app.agents.research_agent import ResearchAgent
from app.agents.analysis_agent import AnalysisAgent
from app.agents.writer_agent import WriterAgent
from app.agents.review_agent import ReviewAgent


class WorkflowState(TypedDict, total=False):
    task_id: str
    task: str
    research: str
    analysis: str
    report: str
    review: str
    status: str
    error: str


research_agent = ResearchAgent()
analysis_agent = AnalysisAgent()
writer_agent = WriterAgent()
review_agent = ReviewAgent()


def research_node(state: WorkflowState):
    print("Research Agent is working...")
    result = research_agent.run(state["task"])
    return {"research": result}


def analysis_node(state: WorkflowState):
    print("Analysis Agent is working...")
    result = analysis_agent.run(
        state["task"],
        state["research"]
    )
    return {"analysis": result}


def writer_node(state: WorkflowState):
    print("Writer Agent is working...")
    result = writer_agent.run(
        state["task"],
        state["research"],
        state["analysis"]
    )
    return {"report": result}


def review_node(state: WorkflowState):
    print("Review Agent is working...")
    result = review_agent.run(
        state["task"],
        state["report"]
    )
    return {
        "review": result,
        "status": "completed"
    }


def build_workflow():
    graph = StateGraph(WorkflowState)

    graph.add_node("research", research_node)
    graph.add_node("analysis", analysis_node)
    graph.add_node("writer", writer_node)
    graph.add_node("review", review_node)

    graph.add_edge(START, "research")
    graph.add_edge("research", "analysis")
    graph.add_edge("analysis", "writer")
    graph.add_edge("writer", "review")
    graph.add_edge("review", END)

    return graph.compile()


workflow = build_workflow()


def run_workflow(task: str, task_id: str = ""):
    initial_state: WorkflowState = {
        "task_id": task_id,
        "task": task,
        "research": "",
        "analysis": "",
        "report": "",
        "review": "",
        "status": "running",
        "error": "",
    }

    try:
        return workflow.invoke(initial_state)

    except Exception as error:
        print(f"Workflow failed: {error}")
        raise