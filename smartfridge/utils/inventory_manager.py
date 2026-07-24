import os
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "inventory.db"


class InventoryManager:
    def __init__(self, db_path: str | None = None):
        self.db_path = db_path or str(DB_PATH)
        self.init_db()

    def init_db(self):
        with sqlite3.connect(self.db_path) as connection:
            connection.execute(
                """
                CREATE TABLE IF NOT EXISTS inventory (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    confidence REAL DEFAULT 0.0,
                    expiry_date TEXT,
                    created_at TEXT NOT NULL
                )
                """
            )
            connection.commit()

    def add_item(self, name: str, confidence: float = 0.0, expiry_date: str | None = None):
        with sqlite3.connect(self.db_path) as connection:
            cursor = connection.execute(
                "INSERT INTO inventory (name, confidence, expiry_date, created_at) VALUES (?, ?, ?, datetime('now'))",
                (name, confidence, expiry_date),
            )
            connection.commit()
            return cursor.lastrowid

    def delete_item(self, item_id: int):
        with sqlite3.connect(self.db_path) as connection:
            connection.execute("DELETE FROM inventory WHERE id = ?", (item_id,))
            connection.commit()

    def list_items(self):
        with sqlite3.connect(self.db_path) as connection:
            connection.row_factory = sqlite3.Row
            rows = connection.execute(
                "SELECT id, name, confidence, expiry_date, created_at FROM inventory ORDER BY id DESC"
            ).fetchall()
            return [dict(row) for row in rows]
