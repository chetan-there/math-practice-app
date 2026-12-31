from random import randint
from fastapi import FastAPI

app = FastAPI(title="Math Practice API")

@app.get("/questions/addition")
def addition_question():
    a, b = randint(1, 50), randint(1, 50)
    return {"a": a, "b": b, "question": f"{a} + {b}"}