"""App FastAPI - BJJ Hypertrophy & T1D tracker.

- API REST sotto il prefisso /api
- In produzione serve anche il frontend React buildato (single service)

Avvio dev:  uvicorn app.main:app --reload
Docs:       http://localhost:8000/docs
"""
import os
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.database import init_db
from app.routers import metrics, program, workouts


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(
    title="BJJ Hypertrophy & T1D Tracker",
    description="Scheda allenamento + nutrizione per atleta BJJ agonista diabetico tipo 1.",
    version="1.0.0",
    lifespan=lifespan,
)

# In dev il frontend Vite (porta 5173) chiama il backend via proxy: stessa origine.
# CORS aperto al dev server come rete di sicurezza.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Tutte le API sotto /api (così non collidono con la SPA servita su /).
app.include_router(program.router, prefix="/api")
app.include_router(workouts.router, prefix="/api")
app.include_router(metrics.router, prefix="/api")


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


# Frontend buildato: servito solo se la cartella esiste (in produzione/Docker).
# In locale (dev) non esiste e l'UI gira sul Vite dev server.
_static_dir = Path(os.getenv("FRONTEND_DIST", Path(__file__).resolve().parent.parent / "static"))
if _static_dir.is_dir():
    app.mount("/", StaticFiles(directory=_static_dir, html=True), name="static")
