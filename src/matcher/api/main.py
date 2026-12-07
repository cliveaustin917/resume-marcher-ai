"""Minimal FastAPI application scaffold for later matching endpoints."""
from fastapi import FastAPI

app = FastAPI(
    title="Resume Matcher AI",
    description="Candidate-to-job matching API scaffold.",
    version="0.1.0",
)


@app.get("/health", tags=["system"])
def health() -> dict[str, str]:
    return {"status": "ok"}
