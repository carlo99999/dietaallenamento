"""Endpoint sola lettura del programma (scheda strutturata)."""
from fastapi import APIRouter, HTTPException

from app import program_data

router = APIRouter(prefix="/program", tags=["program"])


@router.get("")
def get_program() -> dict:
    return program_data.get_full_program()


@router.get("/splits/{split_type}")
def get_split(split_type: str) -> list[dict]:
    splits = {"4day": program_data.SPLIT_4DAY, "3day": program_data.SPLIT_3DAY}
    if split_type not in splits:
        raise HTTPException(status_code=404, detail="Split inesistente (usa 4day o 3day)")
    return splits[split_type]


@router.get("/splits/{split_type}/{day_id}")
def get_day(split_type: str, day_id: str) -> dict:
    splits = {"4day": program_data.SPLIT_4DAY, "3day": program_data.SPLIT_3DAY}
    if split_type not in splits:
        raise HTTPException(status_code=404, detail="Split inesistente")
    for day in splits[split_type]:
        if day["id"].lower() == day_id.lower():
            return day
    raise HTTPException(status_code=404, detail="Giorno inesistente")
