import os
import threading

import uvicorn
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from agents import AGENTS, MODEL_PROMPTS, MODELS
from routes import build_chat_router
from services import generate_chat_response, get_client, stream_chat_response, warmup

load_dotenv()


app = FastAPI(
    title="Kaushix API",
    version="0.4.0",
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
    max_age=86400,
)


app.include_router(build_chat_router(AGENTS))


@app.on_event("startup")
def on_startup():
    threading.Thread(target=warmup, daemon=True).start()


@app.get("/")
def root():
    return {
        "name": "Kaushix API",
        "version": "0.4.0",
        "status": "running",
    }


@app.get("/api/health")
def health():
    return {
        "status": "healthy",
    }


if __name__ == "__main__":
    port = int(os.getenv("PORT", 8000))
    uvicorn.run("app:app", host="0.0.0.0", port=port)
