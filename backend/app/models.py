"""Modelli SQLModel (tabelle) e schemi di creazione.

Tabelle del diario: allenamenti + serie, peso, readiness.
Single-user: nessun campo utente.
"""
from datetime import date

from sqlmodel import Field, SQLModel


# --- Allenamenti ----------------------------------------------------------
class WorkoutLog(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    log_date: date = Field(default_factory=date.today, index=True)
    split: str = Field(description="4day | 3day")
    day_id: str = Field(description="es. G1, G3, A, B")
    after_bjj: bool = Field(default=True)
    bjj_intensity: str | None = Field(default=None, description="tecnico | sparring | gara | off")
    notes: str | None = None


class WorkoutLogCreate(SQLModel):
    log_date: date | None = None
    split: str
    day_id: str
    after_bjj: bool = True
    bjj_intensity: str | None = None
    notes: str | None = None


class SetEntry(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    workout_id: int = Field(foreign_key="workoutlog.id", index=True)
    exercise: str
    set_number: int
    weight_kg: float
    reps: int
    rir: float | None = None


class SetEntryCreate(SQLModel):
    workout_id: int
    exercise: str
    set_number: int
    weight_kg: float
    reps: int
    rir: float | None = None


# --- Peso corporeo --------------------------------------------------------
class BodyweightEntry(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    entry_date: date = Field(default_factory=date.today, index=True, unique=True)
    weight_kg: float


class BodyweightEntryCreate(SQLModel):
    entry_date: date | None = None
    weight_kg: float


# --- Readiness (recupero) -------------------------------------------------
class ReadinessEntry(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    entry_date: date = Field(default_factory=date.today, index=True, unique=True)
    sleep: int = Field(description="1-10")
    doms: int = Field(description="1-10 (10 = nessun dolore)")
    motivation: int = Field(description="1-10")
    hrv: int | None = None
    notes: str | None = None


class ReadinessEntryCreate(SQLModel):
    entry_date: date | None = None
    sleep: int
    doms: int
    motivation: int
    hrv: int | None = None
    notes: str | None = None
