import sqlite3
from datetime import datetime

DATABASE = "history.db"


def open_database():
    connection = sqlite3.connect(DATABASE)
    connection.execute(
        "CREATE TABLE IF NOT EXISTS history "
        "(time TEXT, filename TEXT, health REAL, status TEXT)"
    )
    return connection


def save_result(filename, result):
    now = datetime.now().strftime("%Y-%m-%d %H:%M")

    connection = open_database()
    connection.execute(
        "INSERT INTO history VALUES (?, ?, ?, ?)",
        (now, filename, result["health"], result["status"]),
    )
    connection.commit()
    connection.close()


def load_history():
    connection = open_database()
    rows = connection.execute(
        "SELECT time, filename, health, status FROM history ORDER BY rowid DESC"
    ).fetchall()
    connection.close()
    return rows
