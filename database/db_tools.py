import sqlite3
from langchain_core.tools import tool
from utils.config import DB_FILE

@tool
def list_tables():
    """Mendapatkan daftar semua tabel yang ada di dalam database."""

    print("DB CALL: list_tables")

    with sqlite3.connect(DB_FILE) as conn:

        cursor = conn.cursor()

        cursor.execute(
            "SELECT name FROM sqlite_master WHERE type='table';"
        )

        tables = cursor.fetchall()

        return [t[0] for t in tables]

@tool
def describe_table(table_name: str):
    """Mendapatkan skema kolom dari sebuah tabel tertentu berdasarkan nama tabelnya."""

    print("DB CALL: describe_table")

    with sqlite3.connect(DB_FILE) as conn:

        cursor = conn.cursor()

        cursor.execute(
            f"PRAGMA table_info({table_name});"
        )

        schema = cursor.fetchall()

        return [(col[1], col[2]) for col in schema]

@tool
def execute_query(sql: str):
    """Menjalankan query SQL SELECT pada database untuk mendapatkan data (hanya gunakan query SELECT)."""

    print("DB CALL: execute_query")

    with sqlite3.connect(DB_FILE) as conn:

        cursor = conn.cursor()

        cursor.execute(sql)

        return cursor.fetchall()