"""Test API con DB SQLite temporaneo e override della dependency."""
import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, SQLModel, create_engine
from sqlmodel.pool import StaticPool

from app.database import get_session
from app.main import app


@pytest.fixture(name="client")
def client_fixture():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    SQLModel.metadata.create_all(engine)

    def override_get_session():
        with Session(engine) as session:
            yield session

    app.dependency_overrides[get_session] = override_get_session
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()


def test_health(client):
    assert client.get("/health").json()["status"] == "ok"


def test_program_returns_splits(client):
    data = client.get("/api/program").json()
    assert "4day" in data["splits"]
    assert data["splits"]["4day"][0]["id"] == "G1"
    # back squat presente, front squat assente
    names = [e["name"] for d in data["splits"]["4day"] for e in d["exercises"]]
    assert any("Back squat" in n for n in names)
    assert not any("Front squat" in n for n in names)


def test_split_404(client):
    assert client.get("/api/program/splits/5day").status_code == 404


def test_workout_and_progression_flow(client):
    w = client.post("/api/workouts", json={"split": "4day", "day_id": "G1"}).json()
    wid = w["id"]
    for i in range(1, 4):
        r = client.post(
            "/api/workouts/sets",
            json={"workout_id": wid, "exercise": "Panca inclinata bilanciere", "set_number": i, "weight_kg": 80, "reps": 8, "rir": 2},
        )
        assert r.status_code == 200
    prog = client.get("/api/workouts/progression/Panca inclinata bilanciere").json()
    assert len(prog["history"]) == 3
    assert "aumenta il carico" in prog["suggestion"].lower()


def test_bodyweight_upsert_and_target(client):
    client.post("/api/metrics/bodyweight", json={"entry_date": "2026-06-01", "weight_kg": 85.0})
    client.post("/api/metrics/bodyweight", json={"entry_date": "2026-06-01", "weight_kg": 85.4})
    data = client.get("/api/metrics/bodyweight").json()
    assert len(data["history"]) == 1  # upsert giornaliero
    assert data["target_kg"] == 90.0


def test_readiness_advice(client):
    client.post("/api/metrics/readiness", json={"sleep": 9, "doms": 9, "motivation": 9})
    data = client.get("/api/metrics/readiness").json()
    assert data["latest_advice"] is not None
