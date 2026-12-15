# AgentFlow AI Architecture

The initial architecture consists of:
1. React + TypeScript frontend.
2. FastAPI backend.
3. LangGraph orchestration layer.
4. Specialist agents: orchestrator, research, analysis, writer, and review.
5. Hugging Face inference service.
6. Embedding and retrieval services for RAG.
7. Persistent task and execution history.

Implement and test each layer incrementally. The initial scaffold includes a health-check API and a starter UI; agent execution and model integration are not wired up yet.
