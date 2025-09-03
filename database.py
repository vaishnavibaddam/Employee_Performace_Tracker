import sqlite3

def get_connection():
    conn = sqlite3.connect("employee_tracker.db", check_same_thread=False)
    return conn

def create_tables():
    with open("schema.sql", "r") as f:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.executescript(f.read())
        conn.commit()

def add_employee(name, department, joining_date):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO employees (name, department, joining_date) VALUES (?, ?, ?)", 
                   (name, department, joining_date))
    conn.commit()

def get_employees():
    conn = get_connection()
    cursor = conn.cursor()
    return cursor.execute("SELECT * FROM employees").fetchall()

def assign_task(emp_id, task_name, deadline, status="Pending"):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO tasks (emp_id, task_name, deadline, status) VALUES (?, ?, ?, ?)",
                   (emp_id, task_name, deadline, status))
    conn.commit()

def get_tasks(emp_id=None):
    conn = get_connection()
    cursor = conn.cursor()
    if emp_id:
        return cursor.execute("SELECT * FROM tasks WHERE emp_id = ?", (emp_id,)).fetchall()
    return cursor.execute("SELECT * FROM tasks").fetchall()

def update_task_status(task_id, status):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE tasks SET status = ? WHERE task_id = ?", (status, task_id))
    conn.commit()

def generate_report(emp_id, month):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT 
            SUM(CASE WHEN status = 'Completed' THEN 1 ELSE 0 END),
            SUM(CASE WHEN status != 'Completed' THEN 1 ELSE 0 END)
        FROM tasks
        WHERE emp_id = ? AND deadline LIKE ?
    ''', (emp_id, f'{month}-%'))
    completed, pending = cursor.fetchone()
    completed = completed or 0
    pending = pending or 0
    score = completed * 10 - pending * 5
    cursor.execute("INSERT INTO performance_reports (emp_id, report_month, completed_tasks, pending_tasks, score) VALUES (?, ?, ?, ?, ?)",
                   (emp_id, month, completed, pending, score))
    conn.commit()

def get_reports():
    conn = get_connection()
    cursor = conn.cursor()
    return cursor.execute("SELECT * FROM performance_reports").fetchall()
