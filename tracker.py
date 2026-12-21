import json
import sqlite3
import time
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "runs.db"

def init_db(db_path: Path = DB_PATH) -> None:
    with sqlite3.connect(db_path) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS runs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                run_name TEXT NOT NULL,
                params_json TEXT NOT NULL,
                metrics_json TEXT NOT NULL,
                created_at REAL NOT NULL
            )
            """
        )

def log_run(run_name: str, params: dict, metrics: dict, db_path: Path = DB_PATH) -> int:
    init_db(db_path)
    with sqlite3.connect(db_path) as conn:
        cur = conn.execute(
            "INSERT INTO runs (run_name, params_json, metrics_json, created_at) VALUES (?, ?, ?, ?)",
            (run_name, json.dumps(params), json.dumps(metrics), time.time()),
        )
        return int(cur.lastrowid)
