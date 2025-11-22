"""
FastAPI backend for LMVagueness Chrome Extension
"""
import sys
from pathlib import Path

# Add parent directory to path to import prompt_agent
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from prompt_agent import PromptAgent

app = FastAPI(title="LMVagueness API", version="1.0.0")

# Allow Chrome extension origins
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify exact extension ID
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

agent = PromptAgent()


class PromptRequest(BaseModel):
    prompt: str


class PromptResponse(BaseModel):
    score: float
    coverage: float
    risk_level: str
    word_count: int
    fundamentals: list[dict]
    quick_actions: list[str]
    vague_terms: list[str]
    contributing_factors: list[str]


@app.get("/")
async def root():
    return {"message": "LMVagueness API", "version": "1.0.0"}


@app.post("/analyze", response_model=PromptResponse)
async def analyze_prompt(request: PromptRequest):
    """
    Analyze a prompt and return a detailed report.
    """
    report = agent.analyze(request.prompt)
    
    return PromptResponse(
        score=report.vagueness.score,
        coverage=report.coverage,
        risk_level=report.risk_level,
        word_count=report.vagueness.word_count,
        fundamentals=[
            {
                "name": f.name,
                "met": f.met,
                "score": f.score,
                "evidence": f.evidence,
                "recommendation": f.recommendation,
            }
            for f in report.fundamentals
        ],
        quick_actions=list(report.quick_actions),
        vague_terms=list(report.vagueness.vague_terms),
        contributing_factors=list(report.vagueness.contributing_factors),
    )


@app.get("/health")
async def health():
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

