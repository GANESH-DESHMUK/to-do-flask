import sqlite3

DB_NAME = "todo.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def create_table():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            task_id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            due_date TEXT,
            priority TEXT,
            status TEXT DEFAULT 'Pending'
        )
    """)
    conn.commit()
    conn.close()

def get_all_tasks():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM tasks")
    data = cur.fetchall()
    conn.close()
    return data

def add_task(title, desc, due, priority):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO tasks (title, description, due_date, priority)
        VALUES (?, ?, ?, ?)
    """, (title, desc, due, priority))
    conn.commit()
    conn.close()

def delete_task(task_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM tasks WHERE task_id=?", (task_id,))
    conn.commit()
    conn.close()

def update_status(task_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        UPDATE tasks SET status='Completed' WHERE task_id=?
    """, (task_id,))
    conn.commit()
    conn.close()
