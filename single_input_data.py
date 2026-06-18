def dataset_test():
    test_data = [
        # === 1. BASIC SELECTS & FILTERS (Cases 1-5) ===
        {
            "id": 1,
            "question": "Show all columns for all departments.",
            "expected_sql": "SELECT * FROM departments",
            "expected_row_count": 3,
            "expected_first_result": {"department_id": 1, "department_name": "Engineering"}
        },
        {
            "id": 2,
            "question": "What are the first and last names of all employees?",
            "expected_sql": "SELECT first_name, last_name FROM employees",
            "expected_row_count": 5,
            "expected_first_result": {"first_name": "Alice", "last_name": "Smith"}
        },
        {
            "id": 3,
            "question": "Find all employees who make more than 90000.",
            "expected_sql": "SELECT * FROM employees WHERE salary > 90000",
            "expected_row_count": 3,
            "expected_first_result": {"first_name": "Alice"}
        },
        {
            "id": 4,
            "question": "Get the details of the employee named Diana Prince.",
            "expected_sql": "SELECT * FROM employees WHERE first_name = 'Diana' AND last_name = 'Prince'",
            "expected_row_count": 1,
            "expected_first_result": {"employee_id": 104, "salary": 110000.0}
        },
        {
            "id": 5,
            "question": "Which departments have a budget of at least 300000?",
            "expected_sql": "SELECT * FROM departments WHERE budget >= 300000",
            "expected_row_count": 2,
            "expected_first_result": {"department_name": "Engineering"}
        },

        # === 2. SORTING & LIMITS (Cases 6-10) ===
        {
            "id": 6,
            "question": "List all employees sorted by salary from highest to lowest.",
            "expected_sql": "SELECT * FROM employees ORDER BY salary DESC",
            "expected_row_count": 5,
            "expected_first_result": {"first_name": "Alice", "salary": 120000.0}
        },
        {
            "id": 7,
            "question": "Who is the lowest paid employee?",
            "expected_sql": "SELECT * FROM employees ORDER BY salary ASC LIMIT 1",
            "expected_row_count": 1,
            "expected_first_result": {"first_name": "Evan", "salary": 70000.0}
        },
        {
            "id": 8,
            "question": "List the top 3 highest earning employees.",
            "expected_sql": "SELECT * FROM employees ORDER BY salary DESC LIMIT 3",
            "expected_row_count": 3,
            "expected_first_result": {"first_name": "Alice"}
        },
        {
            "id": 9,
            "question": "Show all departments ordered alphabetically by their name.",
            "expected_sql": "SELECT * FROM departments ORDER BY department_name ASC",
            "expected_row_count": 3,
            "expected_first_result": {"department_name": "Engineering"}
        },
        {
            "id": 10,
            "question": "Show the top 2 departments with the largest budgets.",
            "expected_sql": "SELECT * FROM departments ORDER BY budget DESC LIMIT 2",
            "expected_row_count": 2,
            "expected_first_result": {"department_name": "Engineering", "budget": 500000.0}
        },

        # === 3. BASIC RELATIONAL JOINS (Cases 11-15) ===
        {
            "id": 11,
            "question": "Who is the highest paid person in Engineering and what is their salary?",
            "expected_sql": """
                SELECT e.first_name, e.last_name, e.salary 
                FROM employees e 
                JOIN departments d ON e.department_id = d.department_id 
                WHERE d.department_name = 'Engineering' 
                ORDER BY e.salary DESC LIMIT 1
            """,
            "expected_row_count": 1,
            "expected_first_result": {"first_name": "Alice", "salary": 120000.0}
        },
        {
            "id": 12,
            "question": "Show all employees along with their department names.",
            "expected_sql": """
                SELECT e.*, d.department_name 
                FROM employees e 
                JOIN departments d ON e.department_id = d.department_id
            """,
            "expected_row_count": 5,
            "expected_first_result": {"first_name": "Alice", "department_name": "Engineering"}
        },
        {
            "id": 13,
            "question": "List the first name and department name of everyone in Sales.",
            "expected_sql": """
                SELECT e.first_name, d.department_name 
                FROM employees e 
                JOIN departments d ON e.department_id = d.department_id 
                WHERE d.department_name = 'Sales'
            """,
            "expected_row_count": 2,
            "expected_first_result": {"first_name": "Charlie", "department_name": "Sales"}
        },
        {
            "id": 14,
            "question": "Find the budget of the department where Bob Jones works.",
            "expected_sql": """
                SELECT d.budget 
                FROM departments d 
                JOIN employees e ON d.department_id = e.department_id 
                WHERE e.first_name = 'Bob' AND e.last_name = 'Jones'
            """,
            "expected_row_count": 1,
            "expected_first_result": {"budget": 500000.0}
        },
        {
            "id": 15,
            "question": "Show the names of all employees who work in Marketing.",
            "expected_sql": """
                SELECT e.first_name, e.last_name 
                FROM employees e 
                JOIN departments d ON e.department_id = d.department_id 
                WHERE d.department_name = 'Marketing'
            """,
            "expected_row_count": 1,
            "expected_first_result": {"first_name": "Evan", "last_name": "Wright"}
        },

        # === 4. AGGREGATIONS & GROUP BY (Cases 16-20) ===
        {
            "id": 16,
            "question": "What is the total salary payout for the whole company?",
            "expected_sql": "SELECT SUM(salary) FROM employees",
            "expected_row_count": 1,
            "expected_first_result": {"sum(salary)": 475000.0}
        },
        {
            "id": 17,
            "question": "What is the average salary of an employee?",
            "expected_sql": "SELECT AVG(salary) FROM employees",
            "expected_row_count": 1,
            "expected_first_result": {"avg(salary)": 95000.0}
        },
        {
            "id": 18,
            "question": "How many employees work in the entire company?",
            "expected_sql": "SELECT COUNT(*) FROM employees",
            "expected_row_count": 1,
            "expected_first_result": {"count(*)": 5}
        },
        {
            "id": 19,
            "question": "Calculate the total salary spent per department id.",
            "expected_sql": "SELECT department_id, SUM(salary) FROM employees GROUP BY department_id",
            "expected_row_count": 3,
            "expected_first_result": {"department_id": 1, "SUM(salary)": 215000.0}
        },
        {
            "id": 20,
            "question": "Show the count of employees in each department name.",
            "expected_sql": """
                SELECT d.department_name, COUNT(e.employee_id) 
                FROM departments d 
                LEFT JOIN employees e ON d.department_id = e.department_id 
                GROUP BY d.department_name
            """,
            "expected_row_count": 3,
            "expected_first_result": {"department_name": "Engineering"}
        },

        # === 5. DATE MANIPULATIONS (Cases 21-25) ===
        {
            "id": 21,
            "question": "List all employees hired in the year 2023.",
            "expected_sql": "SELECT * FROM employees WHERE hire_date LIKE '2023%'",
            "expected_row_count": 1,
            "expected_first_result": {"first_name": "Alice"}
        },
        {
            "id": 22,
            "question": "Find employees who were hired after January 1st, 2023.",
            "expected_sql": "SELECT * FROM employees WHERE hire_date > '2023-01-01'",
            "expected_row_count": 3,
            "expected_first_result": {"first_name": "Alice"}
        },
        {
            "id": 23,
            "question": "Who is the most senior employee based on hire date?",
            "expected_sql": "SELECT * FROM employees ORDER BY hire_date ASC LIMIT 1",
            "expected_row_count": 1,
            "expected_first_result": {"first_name": "Diana", "hire_date": "2021-11-20"}
        },
        {
            "id": 24,
            "question": "Who is the newest hire in the company?",
            "expected_sql": "SELECT * FROM employees ORDER BY hire_date DESC LIMIT 1",
            "expected_row_count": 1,
            "expected_first_result": {"first_name": "Evan", "hire_date": "2025-02-14"}
        },
        {
            "id": 25,
            "question": "Show the hire date of Charlie Brown.",
            "expected_sql": "SELECT hire_date FROM employees WHERE first_name = 'Charlie' AND last_name = 'Brown'",
            "expected_row_count": 1,
            "expected_first_result": {"hire_date": "2022-06-01"}
        },

        # === 6. SUBQUERIES & EDGE CASES (Cases 26-30) ===
        {
            "id": 26,
            "question": "Find all employees who make more than the average salary.",
            "expected_sql": "SELECT * FROM employees WHERE salary > (SELECT AVG(salary) FROM employees)",
            "expected_row_count": 2, # Fixed from 3 to 2 because Bob earns exactly the $95k average
            "expected_first_result": {"first_name": "Alice"}
        },
        {
            "id": 27,
            "question": "Find the departments whose budget is less than the total salary payout of the company.",
            "expected_sql": "SELECT * FROM departments WHERE budget < (SELECT SUM(salary) FROM employees)",
            "expected_row_count": 2,
            "expected_first_result": {"department_name": "Sales"}
        },
        {
            "id": 28,
            "question": "Show the department with the highest budget.",
            "expected_sql": "SELECT * FROM departments ORDER BY budget DESC LIMIT 1",
            "expected_row_count": 1,
            "expected_first_result": {"department_name": "Engineering", "budget": 500000.0}
        },
        {
            "id": 29,
            "question": "Find employees whose last name starts with 'S'.",
            "expected_sql": "SELECT * FROM employees WHERE last_name LIKE 'S%'",
            "expected_row_count": 1,
            "expected_first_result": {"first_name": "Alice", "last_name": "Smith"}
        },
        {
            "id": 30,
            "question": "Get employees working in an HR department.",
            "expected_sql": """
                SELECT e.* FROM employees e 
                JOIN departments d ON e.department_id = d.department_id 
                WHERE d.department_name = 'HR'
            """,
            "expected_row_count": 0,
            "expected_first_result": None
        },
        {
            "id": 31,
            "question": "Show all departments with a budget greater than 500,000.",
            "expected_sql": "SELECT * FROM departments WHERE budget > 500000"
        },
        {
            "id": 32,
            "question": "Find the salary of the employee named 'John Doe'.",
            "expected_sql": "SELECT salary FROM employees WHERE first_name = 'John' AND last_name = 'Doe'"
        },
        {
            "id": 33,
            "question": "List all unique department names available.",
            "expected_sql": "SELECT DISTINCT department_name FROM departments"
        },
        {
            "id": 34,
            "question": "Get the details of employees who do not belong to any department.",
            "expected_sql": "SELECT * FROM employees WHERE department_id IS NULL"
        },
        {
            "id": 35,
            "question": "Find all employees whose salary is between 60,000 and 90,000.",
            "expected_sql": "SELECT * FROM employees WHERE salary BETWEEN 60000 AND 90000"
        },

        # --- Aggregate Functions & Grouping (36-41) ---
        {
            "id": 36,
            "question": "What is the maximum salary paid in the company?",
            "expected_sql": "SELECT MAX(salary) FROM employees"
        },
        {
            "id": 37,
            "question": "What is the minimum budget among all departments?",
            "expected_sql": "SELECT MIN(budget) FROM departments"
        },
        {
            "id": 38,
            "question": "Find the total number of departments.",
            "expected_sql": "SELECT COUNT(*) FROM departments"
        },
        {
            "id": 39,
            "question": "Calculate the average budget across all departments.",
            "expected_sql": "SELECT AVG(budget) FROM departments"
        },
        {
            "id": 40,
            "question": "Show the total budget allocated to all departments combined.",
            "expected_sql": "SELECT SUM(budget) FROM departments"
        },
        {
            "id": 41,
            "question": "Get the maximum salary for each department ID.",
            "expected_sql": "SELECT department_id, MAX(salary) FROM employees GROUP BY department_id"
        },

        # --- Joins & Relations (42-47) ---
        {
            "id": 42,
            "question": "List every employee alongside their department name.",
            "expected_sql": "SELECT e.*, d.department_name FROM employees e JOIN departments d ON e.department_id = d.department_id"
        },
        {
            "id": 43,
            "question": "Find all employees working in the 'Marketing' department.",
            "expected_sql": "SELECT e.* FROM employees e JOIN departments d ON e.department_id = d.department_id WHERE d.department_name = 'Marketing'"
        },
        {
            "id": 44,
            "question": "Show the total budget of the department where 'Alice Smith' works.",
            "expected_sql": "SELECT d.budget FROM departments d JOIN employees e ON d.department_id = e.department_id WHERE e.first_name = 'Alice' AND e.last_name = 'Smith'"
        },
        {
            "id": 45,
            "question": "List all departments and include employees even if the department has no employees.",
            "expected_sql": "SELECT d.department_name, e.first_name, e.last_name FROM departments d LEFT JOIN employees e ON d.department_id = e.department_id"
        },
        {
            "id": 46,
            "question": "Find the average salary of employees working in the 'Sales' department.",
            "expected_sql": "SELECT AVG(e.salary) FROM employees e JOIN departments d ON e.department_id = d.department_id WHERE d.department_name = 'Sales'"
        },
        {
            "id": 47,
            "question": "Show the names of departments that currently have no employees assigned to them.",
            "expected_sql": "SELECT d.department_name FROM departments d LEFT JOIN employees e ON d.department_id = e.department_id WHERE e.employee_id IS NULL",
            "expected_row_count": 0 # Matches ground truth (every department has workers right now)
        },

        # --- Advanced Grouping & Having Clauses (48-51) ---
        {
            "id": 48,
            "question": "Identify department IDs that have more than 1 employee.", # Scaled down from > 5
            "expected_sql": "SELECT department_id FROM employees GROUP BY department_id HAVING COUNT(employee_id) > 1"
        },
        {
            "id": 49,
            "question": "List department names where the total salary payout exceeds 200,000.", # Scaled down from > 300k
            "expected_sql": "SELECT d.department_name FROM departments d JOIN employees e ON d.department_id = e.department_id GROUP BY d.department_name HAVING SUM(e.salary) > 200000"
        },
        {
            "id": 50,
            "question": "Show department names that have an average employee salary below 85,000.", # Scaled up from < 50k
            "expected_sql": "SELECT d.department_name FROM departments d JOIN employees e ON d.department_id = e.department_id GROUP BY d.department_name HAVING AVG(e.salary) < 85000"
        },
        {
            "id": 51,
            "question": "Find the department IDs where the lowest salary is at least 40,000.",
            "expected_sql": "SELECT department_id FROM employees GROUP BY department_id HAVING MIN(salary) >= 40000"
        },

        # --- Ordering, Limiting & String Ops (52-56) ---
        {
            "id": 52,
            "question": "List the top 3 highest-paid employees.",
            "expected_sql": "SELECT * FROM employees ORDER BY salary DESC LIMIT 3"
        },
        {
            "id": 53,
            "question": "Show the 5 most recently hired employees.",
            "expected_sql": "SELECT * FROM employees ORDER BY hire_date DESC LIMIT 5"
        },
        {
            "id": 54,
            "question": "Find all employees whose first name contains the letter 'a' anywhere.",
            "expected_sql": "SELECT * FROM employees WHERE first_name LIKE '%a%'"
        },
        {
            "id": 55,
            "question": "Find all departments whose name ends with 'ing'.", # Changed matching suffix from 'Operations'
            "expected_sql": "SELECT * FROM departments WHERE department_name LIKE '%ing'"
        },
        {
            "id": 56,
            "question": "List all employees ordered alphabetically by their last name, then first name.",
            "expected_sql": "SELECT * FROM employees ORDER BY last_name ASC, first_name ASC"
        },

        # --- Complex Subqueries (57-60) ---
        {
            "id": 57,
            "question": "Find employees who earn more than any employee in department 2.",
            "expected_sql": "SELECT * FROM employees WHERE salary > (SELECT MAX(salary) FROM employees WHERE department_id = 2)"
        },
        {
            "id": 58,
            "question": "Find the department with the lowest total salary spending.",
            "expected_sql": "SELECT department_id FROM employees GROUP BY department_id ORDER BY SUM(salary) ASC LIMIT 1"
        },
        {
            "id": 59,
            "question": "Show the details of the employee who has the exact median salary or is closest to the average salary.",
            "expected_sql": "SELECT * FROM employees WHERE salary >= (SELECT AVG(salary) FROM employees) ORDER BY salary ASC LIMIT 1"
        },
        {
            "id": 60,
            "question": "Find all employees who work in departments with a budget higher than the average budget of all departments.",
            "expected_sql": "SELECT e.* FROM employees e JOIN departments d ON e.department_id = d.department_id WHERE d.budget > (SELECT AVG(budget) FROM departments)"
        }
    ]
    return test_data