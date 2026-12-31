from fastapi.testclient import TestClient

import database
import main

client = TestClient(main.app)


def test_workout_updates_streak(tmp_path, monkeypatch):
    monkeypatch.setattr(database, "DB_PATH", tmp_path / "test.db")
    database.init_db()

    workout = client.get("/workout/daily").json()
    assert len(workout) == 12

    for q in workout:
        response = client.post("/answers", json={"id": q["id"], "answer": "0"})
        assert response.status_code == 200

    assert client.get("/streak").json() == {"streak": 1}
