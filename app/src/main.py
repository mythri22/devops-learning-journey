import os

import psycopg
from psycopg.rows import dict_row
from fastapi import FastAPI

DATABASE_URL = os.environ["DATABASE_URL"]

app = FastAPI()


def get_conn():
    return psycopg.connect(DATABASE_URL, row_factory=dict_row)


with get_conn() as conn:
    conn.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id   SERIAL PRIMARY KEY,
            job  TEXT NOT NULL,
            done BOOLEAN NOT NULL DEFAULT FALSE
        )
    """)


@app.get("/")
def read_root():
    return {"message": "Welcome to inside the docker"}


@app.get("/tasks")
def get_tasks():
    with get_conn() as conn:
        return conn.execute("SELECT id, job, done FROM tasks ORDER BY id").fetchall()


@app.post("/tasks")
def add_task(task_var: dict):
    with get_conn() as conn:
        return conn.execute(
            "INSERT INTO tasks (job, done) VALUES (%s, %s) RETURNING id, job, done",
            (task_var["job"], task_var.get("done", False)),
        ).fetchone()
