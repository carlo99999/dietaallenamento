"""Allenamenti: log sedute + serie, con suggerimento di progressione."""
from datetime import date

from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select

from app.database import get_session
from app.models import SetEntry, SetEntryCreate, WorkoutLog, WorkoutLogCreate

router = APIRouter(prefix="/workouts", tags=["workouts"])


@router.post("", response_model=WorkoutLog)
def create_workout(payload: WorkoutLogCreate, session: Session = Depends(get_session)) -> WorkoutLog:
    workout = WorkoutLog(
        log_date=payload.log_date or date.today(),
        split=payload.split,
        day_id=payload.day_id,
        after_bjj=payload.after_bjj,
        bjj_intensity=payload.bjj_intensity,
        notes=payload.notes,
    )
    session.add(workout)
    session.commit()
    session.refresh(workout)
    return workout


@router.get("", response_model=list[WorkoutLog])
def list_workouts(session: Session = Depends(get_session)) -> list[WorkoutLog]:
    return session.exec(select(WorkoutLog).order_by(WorkoutLog.log_date.desc())).all()


@router.get("/{workout_id}")
def get_workout(workout_id: int, session: Session = Depends(get_session)) -> dict:
    workout = session.get(WorkoutLog, workout_id)
    if not workout:
        raise HTTPException(status_code=404, detail="Allenamento inesistente")
    sets = session.exec(select(SetEntry).where(SetEntry.workout_id == workout_id)).all()
    return {"workout": workout, "sets": sets}


@router.delete("/{workout_id}", status_code=204)
def delete_workout(workout_id: int, session: Session = Depends(get_session)) -> None:
    workout = session.get(WorkoutLog, workout_id)
    if not workout:
        raise HTTPException(status_code=404, detail="Allenamento inesistente")
    for entry in session.exec(select(SetEntry).where(SetEntry.workout_id == workout_id)).all():
        session.delete(entry)
    session.delete(workout)
    session.commit()


@router.post("/sets", response_model=SetEntry)
def add_set(payload: SetEntryCreate, session: Session = Depends(get_session)) -> SetEntry:
    if not session.get(WorkoutLog, payload.workout_id):
        raise HTTPException(status_code=404, detail="Allenamento inesistente")
    entry = SetEntry.model_validate(payload)
    session.add(entry)
    session.commit()
    session.refresh(entry)
    return entry


@router.delete("/sets/{set_id}", status_code=204)
def delete_set(set_id: int, session: Session = Depends(get_session)) -> None:
    entry = session.get(SetEntry, set_id)
    if not entry:
        raise HTTPException(status_code=404, detail="Serie inesistente")
    session.delete(entry)
    session.commit()


@router.get("/progression/{exercise}")
def progression(exercise: str, session: Session = Depends(get_session)) -> dict:
    """Storico per esercizio + suggerimento di doppia progressione.

    Regola: se l'ultima sessione ha raggiunto il top del range su tutte le
    serie, suggerisce di aumentare il carico; altrimenti aggiungere reps.
    """
    stmt = (
        select(SetEntry, WorkoutLog.log_date)
        .join(WorkoutLog, SetEntry.workout_id == WorkoutLog.id)
        .where(SetEntry.exercise == exercise)
        .order_by(WorkoutLog.log_date.desc())
    )
    rows = session.exec(stmt).all()
    history = [
        {"date": str(d), "set": s.set_number, "weight_kg": s.weight_kg, "reps": s.reps, "rir": s.rir}
        for s, d in rows
    ]
    suggestion = None
    if rows:
        last_date = rows[0][1]
        last_sets = [s for s, d in rows if d == last_date]
        top_reps = max((s.reps for s in last_sets), default=0)
        all_top = all(s.reps >= top_reps for s in last_sets) and len(last_sets) >= 2
        max_weight = max((s.weight_kg for s in last_sets), default=0)
        if all_top:
            suggestion = (
                f"Tutte le serie al top ({top_reps} reps). Sessione prossima: "
                f"aumenta il carico a ~{round(max_weight + 2.5, 1)} kg e torna al bottom del range."
            )
        else:
            suggestion = "Aggiungi 1 rep per serie mantenendo il carico, fino a chiudere il top del range."
    return {"exercise": exercise, "history": history, "suggestion": suggestion}
