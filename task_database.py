
import sqlite3
from datetime import date, time


def create_table():
    conn = sqlite3.connect("tasks.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            date TEXT,
            time TEXT,
            priority TEXT,
            status TEXT
        )
    """)

    conn.commit()
    conn.close()


def add_task(name, task_date, task_time, priority):
    conn = sqlite3.connect("tasks.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO tasks (name, date, time, priority, status)
        VALUES (?, ?, ?, ?, ?)
    """, (name, str(task_date), str(task_time), priority, "Pending"))

    conn.commit()
    conn.close()


def get_tasks():
    conn = sqlite3.connect("tasks.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM tasks")
    rows = cursor.fetchall()
    conn.close()

    tasks = []

    for row in rows:
        tasks.append({
            "id": row[0],
            "name": row[1],
            "date": date.fromisoformat(row[2]),
            "time": time.fromisoformat(row[3]),
            "priority": row[4],
            "status": row[5]
        })

    return tasks


def update_task(task_id, name, task_date, task_time, priority, status):
    conn = sqlite3.connect("tasks.db")
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE tasks
        SET name=?, date=?, time=?, priority=?, status=?
        WHERE id=?
    """, (name, str(task_date), str(task_time), priority, status, task_id))

    conn.commit()
    conn.close()


def delete_task(task_id):
    conn = sqlite3.connect("tasks.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM tasks WHERE id=?",
        (task_id,)
    )

    conn.commit()
    conn.close()
