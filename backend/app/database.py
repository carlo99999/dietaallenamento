"""Configurazione database via SQLModel.

Usa DATABASE_URL se presente (es. Postgres su Railway), altrimenti ricade su
un file SQLite locale per lo sviluppo. Railway fornisce DATABASE_URL nel formato
`postgresql://...`, che normalizziamo al driver psycopg 3.
"""
import os
from collections.abc import Iterator
from pathlib import Path

from sqlmodel import Session, SQLModel, create_engine


def _resolve_url() -> str:
    url = os.getenv("DATABASE_URL")
    if not url:
        db_path = Path(__file__).resolve().parent.parent / "data.db"
        return f"sqlite:///{db_path}"
    # SQLAlchemy 2.x vuole il driver esplicito per psycopg 3
    if url.startswith("postgres://"):
        url = url.replace("postgres://", "postgresql+psycopg://", 1)
    elif url.startswith("postgresql://"):
        url = url.replace("postgresql://", "postgresql+psycopg://", 1)
    return url


DATABASE_URL = _resolve_url()
_is_sqlite = DATABASE_URL.startswith("sqlite")

ENGINE = create_engine(
    DATABASE_URL,
    echo=False,
    pool_pre_ping=not _is_sqlite,
    connect_args={"check_same_thread": False} if _is_sqlite else {},
)


def init_db() -> None:
    """Crea le tabelle se non esistono. Importa i modelli per registrarli."""
    from app import models  # noqa: F401  (side-effect: registra le tabelle)

    SQLModel.metadata.create_all(ENGINE)


def get_session() -> Iterator[Session]:
    with Session(ENGINE) as session:
        yield session
