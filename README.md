# AgentFlow AI

A multi-agent workflow automation platform built with React, TypeScript, FastAPI, LangGraph, and Hugging Face models.

## Project structure

- `backend/` – FastAPI application, agents, LangGraph workflows, tools, services, and tests.
- `frontend/` – React + TypeScript application.
- `docs/` – Project documentation.
- `storage/` – Local uploads and generated artifacts (not committed).
- `scripts/` – Helper scripts.

## Prerequisites

- Python 3.12+
- Node.js 20+
- npm

## Backend setup (Windows PowerShell)

```powershell
cd backend
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000/docs

If PowerShell blocks virtual-environment activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## Frontend setup

Open a second terminal:

```powershell
cd frontend
npm install
npm run dev
```

Open the URL printed by Vite (normally http://localhost:5173).

## Hugging Face configuration

Add your Hugging Face token and selected model ID to `backend/.env`. Never commit `.env` or share your token.

```env
HF_TOKEN=your_token_here
HF_MODEL=your_model_id_here
```

The initial scaffold starts with a health-check API and a minimal frontend. Agent orchestration, model integration, RAG, authentication, and persistence are planned modules to implement incrementally.
