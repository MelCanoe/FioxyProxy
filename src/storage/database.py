# ===== Imports =====

import sqlite3
import json
from pathlib import Path


# ===== Classes =====

class Database:
    def __init__(self, dbPath: str = None) -> None:
        if dbPath is None:
            dataDir = Path(__file__).parent.parent.parent / "data"
            dataDir.mkdir(exist_ok=True)
            dbPath = str(dataDir / "database.db")
        self.dbPath = dbPath
        self.conn = sqlite3.connect(dbPath, check_same_thread=False)
        self.conn.row_factory = sqlite3.Row
        self._create_tables()

    def _create_tables(self) -> None:
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS requests (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp REAL,
                method TEXT,
                url TEXT,
                host TEXT,
                path TEXT,
                request_headers TEXT,
                request_body BLOB,
                status_code INTEGER,
                response_headers TEXT,
                response_body BLOB,
                duration REAL
            )
        """)
        self.conn.commit()

    def _serialize_row(self, row):
        data = dict(row)
        for key in ('request_body', 'response_body'):
            if isinstance(data.get(key), bytes):
                try:
                    data[key] = data[key].decode("utf-8", errors="replace")
                except Exception:
                    data[key] = "(binary data)"
        return data

    def save_flow(self, flowData: dict) -> int:
        cursor = self.conn.execute("""
            INSERT INTO requests
            (
                timestamp, method, url,
                host, path, request_headers,
                request_body, status_code,
                response_headers, response_body,
                duration
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            flowData["timestamp"], flowData["method"], flowData["url"],
            flowData["host"], flowData["path"],
            json.dumps(flowData["request_headers"]),
            flowData.get("request_body"),
            flowData.get("status_code"),
            json.dumps(flowData.get("response_headers", {})),
            flowData.get("response_body"),
            flowData.get("duration")
        ))
        self.conn.commit()
        return cursor.lastrowid

    def get_all(self, limit: int = 500):
        rows = self.conn.execute(
            "SELECT * FROM requests ORDER BY id DESC LIMIT ?", (limit,)
        ).fetchall()
        return [self._serialize_row(row) for row in rows]

    def get_by_id(self, requestId: int):
        row = self.conn.execute(
            "SELECT * FROM requests WHERE id = ?", (requestId,)
        ).fetchone()
        return self._serialize_row(row) if row else None

    def clear_all(self):
        self.conn.execute("DELETE FROM requests")
        self.conn.commit()
