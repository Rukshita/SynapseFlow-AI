from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes import router
app = FastAPI(
    title="AgentFlow AI API",
    description="Multi-Agent Workflow Automation Platform",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)
@app.get("/")
async def home():
    return {
        "project": "AgentFlow AI",
        "message": "Welcome to AgentFlow AI!",
        "status": "running",
    }


@app.get("/health")
async def health():
    return {"status": "healthy"}
