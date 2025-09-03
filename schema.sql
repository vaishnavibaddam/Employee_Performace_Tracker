CREATE TABLE IF NOT EXISTS employees (
    emp_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    department TEXT,
    joining_date DATE
);

CREATE TABLE IF NOT EXISTS tasks (
    task_id INTEGER PRIMARY KEY AUTOINCREMENT,
    emp_id INTEGER,
    task_name TEXT,
    deadline DATE,
    status TEXT CHECK(status IN ('Pending', 'In Progress', 'Completed')),
    FOREIGN KEY (emp_id) REFERENCES employees(emp_id)
);

CREATE TABLE IF NOT EXISTS performance_reports (
    report_id INTEGER PRIMARY KEY AUTOINCREMENT,
    emp_id INTEGER,
    report_month TEXT,
    completed_tasks INTEGER,
    pending_tasks INTEGER,
    score INTEGER,
    FOREIGN KEY (emp_id) REFERENCES employees(emp_id)
);