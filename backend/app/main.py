from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes import router
app = FastAPI(
    title="SynapseFlow AI API",
    description="AI-Powered Multi-Agent Workflow Automation Platform",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "https://synapseflow-ai.netlify.app"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)
@app.get("/")
async def home():
    return {
        "project": "SynapseFlow AI",
        "message": "Welcome to SynapseFlow AI!",
        "status": "running",
    }


@app.get("/health")
async def health():
    return {"status": "healthy"}
