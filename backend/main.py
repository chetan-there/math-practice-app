from datetime import date, timedelta
from fractions import Fraction
from random import choice
from uuid import uuid4

from fastapi import FastAPI, HTTPException, Path, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

import database
from questions import GENERATORS

app = FastAPI(title="Math Practice API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # React dev server
    allow_methods=["*"],
    allow_headers=["*"],
)
database.init_db()


class Answer(BaseModel):
    id: int
    answer: str = Field(min_length=1, max_length=20)


def create_question(conn, topic, max_number, workout_id=None):
    prompt, answer = GENERATORS[topic](max_number)
    cursor = conn.execute(
        "INSERT INTO questions (answer, workout_id) VALUES (?, ?)",
        (str(answer), workout_id),
    )
    return {"id": cursor.lastrowid, "question": prompt}


@app.get("/topics")
def topics():
    return list(GENERATORS)


@app.get("/tables/{number}")
def table(number: int = Path(ge=1, le=50)):
    return {"number": number, "table": [number * i for i in range(1, 11)]}


@app.get("/questions/{topic}")
def get_questions(
    topic: str,
    count: int = Query(10, ge=1, le=50),
    max_number: int = Query(50, ge=5, le=100),
):
    if topic not in GENERATORS:
        raise HTTPException(404, "Unknown topic")
    with database.connect() as conn:
        return [create_question(conn, topic, max_number) for _ in range(count)]


@app.get("/workout/daily")
def daily_workout():
    workout_id = str(uuid4())
    with database.connect() as conn:
        return [
            create_question(conn, choice(list(GENERATORS)), 50, workout_id)
            for _ in range(12)
        ]


@app.post("/answers")
def check_answer(data: Answer):
    try:
        if "e" in data.answer.lower():  # blocks huge inputs like 1e999999999
            raise ValueError
        given = Fraction(data.answer.strip())
    except (ValueError, ZeroDivisionError):
        raise HTTPException(422, "Enter a number like 12, 0.5 or 3/4")

    with database.connect() as conn:
        row = conn.execute(
            "SELECT answer, workout_id FROM questions WHERE id = ?", (data.id,)
        ).fetchone()
        if row is None:
            raise HTTPException(404, "Question not found")
        answer, workout_id = row

        updated = conn.execute(
            "UPDATE questions SET answered = 1 WHERE id = ? AND answered = 0",
            (data.id,),
        )
        if updated.rowcount == 0:
            raise HTTPException(409, "Already answered")

        if workout_id:
            left = conn.execute(
                "SELECT COUNT(*) FROM questions "
                "WHERE workout_id = ? AND answered = 0",
                (workout_id,),
            ).fetchone()[0]
            if left == 0:
                conn.execute(
                    "INSERT OR IGNORE INTO days VALUES (?)",
                    (date.today().isoformat(),),
                )

    return {"correct": given == Fraction(answer), "answer": answer}


@app.get("/streak")
def streak():
    with database.connect() as conn:
        days = {row[0] for row in conn.execute("SELECT day FROM days")}
    day = date.today()
    if day.isoformat() not in days:
        day -= timedelta(days=1)  # today is not over yet
    count = 0
    while day.isoformat() in days:
        count += 1
        day -= timedelta(days=1)
    return {"streak": count}
