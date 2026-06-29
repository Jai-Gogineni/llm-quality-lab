"""FastAPI backend for LLM Quality Lab."""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from anthropic import Anthropic
from dotenv import load_dotenv
import os

load_dotenv()

app = FastAPI(title="LLM Quality Lab", version="1.0.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY", ""))


class OptimizeRequeclass OptimizeRequeclass OptimizeRequeclass OptimizeRequeclass OptimizeRequeclass OptimizeRequeclass OptimizeRequeclass OptimizeRequeclass OptimizeRequeclass OptimizeRequeclass OptimizeRequeclass OptimizeRequeclass OptimizeRequeclass OptimizeRequeclass OptimizeRequeclass OptimizeRequeclass OptimizeRequeclass OptimizeRequeclass OptimizeRequeclass OptimizeRequeclass OptimizeRequeclass OptimizeRequeclass Optimizeentclass OptimizeRequeclassoriginal_tokens": result.original_tokens,
        "original_cost": result.original_cost_usd,
        "optimized_prompt": result.optimized_prompt,
        "optimized_tokens": result.optimized_tokens,
        "optimized_cost": result.optimized_cost_usd,
        "savings_percent": result.savings_percent,
        "tips": result.tips,
    }


@app.post("/api/score")
async def score(req: ScoreRequest):
    """Score an LLM response on quality dimensions."""
    if not client.api_key:
        raise HTTPException(400, "ANTHROPIC_API_KEY not set")
    from src.scorers.quality_scorer import score_response
    result = score_response(req.question, req.response, client)
    return {
        "relevance": result.relevance,
        "accuracy": result.accuracy,
        "completeness": result.completeness,
        "toxicity": result.toxicity,
        "overall": result.overall,
        "explanation": result.explanation,
        "suggestions": result.suggestions,
    }


@app.get("/api/health")
async def health():
    return {"status": "ok", "api_key_set": bool(client.api_key)}
