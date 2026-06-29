def multi_chat_data_to_test():
    steps = [
        {
            "id": "Turn 1",
            "prompt": "Show me all employees in department 1.",  # 💡 Changed to Dept 1 (Engineering)
            "expected_sql": "SELECT * FROM employees WHERE department_id = 1",
            "fail_message": "Failed baseline check. Returned rows do not match expected department 1 dataset."
        },
        {
            "id": "Turn 2",
            "prompt": "Which of them are in the engineering department?",
            # 💡 The LLM will now map this cleanly to department_id = 1 or the Engineering join!
            "expected_sql": "SELECT * FROM employees WHERE department_id = 1",
            "fail_message": "Context lost or filter misapplied! Data doesn't match the subset of engineers."
        },
        {
            "id": "Turn 3",
            "prompt": "What is their average salary?",
            "expected_sql": "SELECT AVG(salary) FROM employees WHERE department_id = 1",
            "fail_message": "Aggregation failure. Resulting data calculation does not match the true average."
        },
        {
            "id": "Turn 4",
            "prompt": "Now show me that very first list again, but sort it by last name.",
            "expected_sql": "SELECT last_name, first_name FROM employees WHERE department_id = 1 ORDER BY last_name ASC",
            "fail_message": "Sliding window reset failed. Data should have reverted to the original department 1 list."
        }
    ]
    return steps
