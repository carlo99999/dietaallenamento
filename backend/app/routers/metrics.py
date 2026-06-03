"""Peso corporeo + readiness, con media mobile e suggerimento autoregolazione."""
from datetime import date, timedelta

from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select

from app.database import get_session
from app.models import (
    BodyweightEntry,
    BodyweightEntryCreate,
    ReadinessEntry,
    ReadinessEntryCreate,
)

router = APIRouter(prefix="/metrics", tags=["metrics"])

TARGET_WEIGHT = 90.0


# --- Peso -----------------------------------------------------------------
@router.post("/bodyweight", response_model=BodyweightEntry)
def add_bodyweight(payload: BodyweightEntryCreate, session: Session = Depends(get_session)) -> BodyweightEntry:
    entry_date = payload.entry_date or date.today()
    existing = session.exec(select(BodyweightEntry).where(BodyweightEntry.entry_date == entry_date)).first()
    if existing:
        existing.weight_kg = payload.weight_kg  # upsert giornaliero
        session.add(existing)
        session.commit()
        session.refresh(existing)
        return existing
    entry = BodyweightEntry(entry_date=entry_date, weight_kg=payload.weight_kg)
    session.add(entry)
    session.commit()
    session.refresh(entry)
    return entry


@router.get("/bodyweight")
def bodyweight_history(session: Session = Depends(get_session)) -> dict:
    entries = session.exec(select(BodyweightEntry).order_by(BodyweightEntry.entry_date)).all()
    history = [{"date": str(e.entry_date), "weight_kg": e.weight_kg} for e in entries]

    # Media mobile a 7 giorni sull'ultima settimana di dati
    weekly_avg = None
    trend = None
    if entries:
        last = entries[-1].entry_date
        week = [e.weight_kg for e in entries if e.entry_date > last - timedelta(days=7)]
        weekly_avg = round(sum(week) / len(week), 2)
        prev = [e.weight_kg for e in entries if last - timedelta(days=14) < e.entry_date <= last - timedelta(days=7)]
        if prev:
            delta = weekly_avg - round(sum(prev) / len(prev), 2)
            trend = round(delta, 2)
    return {
        "history": history,
        "weekly_avg": weekly_avg,
        "weekly_trend_kg": trend,
        "target_kg": TARGET_WEIGHT,
        "to_target_kg": round(TARGET_WEIGHT - weekly_avg, 2) if weekly_avg else None,
        "advice": _weight_advice(trend),
    }


def _weight_advice(trend: float | None) -> str:
    if trend is None:
        return "Servono almeno 2 settimane di dati per il trend."
    if trend > 0.5:
        return "Salita >0.5 kg/sett: rischio grasso. Taglia ~150-200 kcal."
    if trend < 0.1:
        return "Quasi fermo: se persiste 2 settimane, aggiungi ~150 kcal."
    return "Rate ottimale per lean bulk (~0.2-0.35 kg/sett). Mantieni."


# --- Readiness ------------------------------------------------------------
@router.post("/readiness", response_model=ReadinessEntry)
def add_readiness(payload: ReadinessEntryCreate, session: Session = Depends(get_session)) -> ReadinessEntry:
    entry_date = payload.entry_date or date.today()
    existing = session.exec(select(ReadinessEntry).where(ReadinessEntry.entry_date == entry_date)).first()
    if existing:
        for field in ("sleep", "doms", "motivation", "hrv", "notes"):
            setattr(existing, field, getattr(payload, field))
        session.add(existing)
        session.commit()
        session.refresh(existing)
        return existing
    entry = ReadinessEntry(
        entry_date=entry_date,
        sleep=payload.sleep,
        doms=payload.doms,
        motivation=payload.motivation,
        hrv=payload.hrv,
        notes=payload.notes,
    )
    session.add(entry)
    session.commit()
    session.refresh(entry)
    return entry


@router.get("/readiness")
def readiness_history(session: Session = Depends(get_session)) -> dict:
    entries = session.exec(select(ReadinessEntry).order_by(ReadinessEntry.entry_date.desc())).all()
    latest = entries[0] if entries else None
    advice = None
    if latest:
        score = (latest.sleep + latest.doms + latest.motivation) / 3
        if score >= 7.5:
            advice = "Readiness alta: seduta come da programma, eventualmente +1 set sul prioritario."
        elif score >= 5:
            advice = "Readiness media: programma invariato, RIR +1."
        else:
            advice = "Readiness bassa: solo top set + accessori leggeri, oppure mobility/skill."
    return {"history": entries, "latest_advice": advice}


@router.delete("/readiness/{entry_id}", status_code=204)
def delete_readiness(entry_id: int, session: Session = Depends(get_session)) -> None:
    entry = session.get(ReadinessEntry, entry_id)
    if not entry:
        raise HTTPException(status_code=404, detail="Voce inesistente")
    session.delete(entry)
    session.commit()
