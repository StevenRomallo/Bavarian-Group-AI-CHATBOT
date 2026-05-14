import os
import sqlite3

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
db_path = os.path.join(BASE_DIR, "bavarian.db")

def ask_agent(prompt, history=None):

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    prompt_lower = prompt.lower()

    if "lines" in prompt_lower:

        cursor.execute("SELECT * FROM bavarian_lines")

        data = cursor.fetchall()

        result = "🚌 Bavarian Lines Armada:\\n\\n"

        for item in data:
            result += f"{item[1]} | {item[3]} | {item[4]}\\n"

        conn.close()

        return result

    conn.close()

    return "Data tidak ditemukan."
