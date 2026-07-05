"""
AI essay co-writer for academics
"""

from fastapi import FastAPI
import import json
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import json

app = FastAPI(title="essay-co-writer", description="AI essay co-writer for academics")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
async def health():
    return {"status": "ok", "project": "essay-co-writer"}


@app.get("/api/info")
async def info():
    return {"name": "essay-co-writer", "description": "AI essay co-writer for academics"}
