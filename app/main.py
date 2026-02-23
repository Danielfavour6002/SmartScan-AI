from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.routes import health, analysis, research, glossary

app = FastAPI(
    title="SmartScan AI Backend",
    description="Medical AI Assistant API for Nigeria - Powered by LangChain",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router)
app.include_router(analysis.router)
app.include_router(research.router)
app.include_router(glossary.router)

@app.get("/")
async def root():
    return {
        "message": "Welcome to MediCare AI Backend",
        "version": "1.0.0",
        "powered_by": "LangChain + Google Gemini",
        "docs": "/docs",
        "status": "running"
    }