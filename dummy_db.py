import sqlite3


def build_dummy_database():
    database_name = "company_store.db"
    print(f"🛠️ Creating local database: {database_name}...")

    # Connect to SQLite (this automatically creates the file if it doesn't exist)
    conn = sqlite3.connect(database_name)
    cursor = conn.cursor()

    # 1. Create Tables
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS departments (
        department_id INTEGER PRIMARY KEY AUTOINCREMENT,
        department_name TEXT NOT NULL,
        budget REAL NOT NULL
    );
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS employees (
        employee_id INTEGER PRIMARY KEY AUTOINCREMENT,
        first_name TEXT NOT NULL,
        last_name TEXT NOT NULL,
        department_id INTEGER,
        salary REAL NOT NULL,
        hire_date TEXT,
        FOREIGN KEY (department_id) REFERENCES departments(department_id)
    );
    """)

    # 2. Clear out old data if re-running script
    cursor.execute("DELETE FROM employees;")
    cursor.execute("DELETE FROM departments;")

    # 3. Insert Dummy Data
    departments_data = [
        (1, 'Engineering', 500000.00),
        (2, 'Sales', 350000.00),
        (3, 'Marketing', 150000.00)
    ]
    cursor.executemany("INSERT INTO departments VALUES (?, ?, ?);", departments_data)

    employees_data = [
        (101, 'Alice', 'Smith', 1, 120000.00, '2023-01-15'),
        (102, 'Bob', 'Jones', 1, 95000.00, '2024-03-10'),
        (103, 'Charlie', 'Brown', 2, 80000.00, '2022-06-01'),
        (104, 'Diana', 'Prince', 2, 110000.00, '2021-11-20'),
        (105, 'Evan', 'Wright', 3, 70000.00, '2025-02-14')
    ]
    cursor.executemany("INSERT INTO employees VALUES (?, ?, ?, ?, ?, ?);", employees_data)

    # Save changes and close connection
    conn.commit()
    conn.close()
    print("✅ Dummy database built successfully with mock tables and records!")


if __name__ == "__main__":
    build_dummy_database()