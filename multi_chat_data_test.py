from multi_chat_data import multi_chat_data_to_test
import requests
from requests.exceptions import RequestException
import pandas as pd

steps = multi_chat_data_to_test()
URL = "http://127.0.0.1:8000/v0.1.0/results"

def run_multi_chat_experiment():
    chat_history = []
    print("starting multi chat experiment")
    total_passed = 0

    for step in steps:
        print(f"\n🏃 Executing {step['id']}")
        print(f"💬 User says: '{step['prompt']}'")

        payload = {
            "user": "advanced_accuracy_user",
            "query": step["prompt"],
            "history": chat_history
        }

        try:
            # 2. Query your live API endpoint
            response = requests.post(URL, json=payload, timeout=12)

            if response.status_code == 200:
                api_json = response.json()
                generated_sql = api_json.get("response", "")

                print(f"🤖 Generated SQL: {generated_sql.strip()}")

                # 3. Process the API data payload into a DataFrame
                api_data = api_json.get("data", [])
                df_llm = pd.DataFrame(api_data)
                # 4. Generate the truth baseline using the test runner's expected query
                # To do this safely over HTTP, we execute the 'expected_sql' against the model by
                # momentarily sending it to the API cleanly without history to capture its table.
                baseline_payload = {"user": "baseline_check", "query": step["expected_sql"], "history": []}
                baseline_resp = requests.post(URL, json=baseline_payload, timeout=12)

                if baseline_resp.status_code != 200:
                    print("⚠️  Skipping validation: Could not execute expected baseline query.")
                    continue

                df_expected = pd.DataFrame(baseline_resp.json().get("data", []))
                # 5. ADVANCED DATA EVALUATION MATRIX (Subset Check)
                is_row_count_correct = (len(df_llm) == len(df_expected))
                is_data_correct = False
                if not df_llm.empty and not df_expected.empty:
                    # Convert matrices to raw string matrices
                    llm_matrix = df_llm.astype(str).sort_values(by=list(df_llm.columns)).values
                    expected_matrix = df_expected.astype(str).sort_values(by=list(df_expected.columns)).values

                    llm_set = set(tuple(row) for row in llm_matrix)
                    expected_set = set(tuple(row) for row in expected_matrix)

                    # ✅ FIXED DIRECTION: Are the expected truth columns present somewhere inside the LLM's wider row?
                    is_data_correct = all(
                        any(set(exp_row).issubset(set(llm_row)) for llm_row in llm_set)
                        for exp_row in expected_set
                    )
                elif df_llm.empty and df_expected.empty:
                    is_data_correct = True

                # 6. Final Data Verdict Checks
                if is_row_count_correct and is_data_correct:
                    print("✅ DATA CHECK: PASSED (Factual data payload matches target metrics)")
                    print(f"expected: '{step['expected_sql']}'")
                    total_passed += 1
                else:
                    print("❌ DATA CHECK: FAILED!")
                    print(f"   ⚠️ Reason: {step['fail_message']}")
                    print(f"   📊 Rows Found: {len(df_llm)} | Rows Expected: {len(df_expected)}")
                    print(f"expected: '{step['expected_sql']}'")

                # 7. Update UI context history simulator
                chat_history.append({"role": "user", "content": step["prompt"]})
                chat_history.append({"role": "assistant", "content": generated_sql})
                print("-" * 75)

            else:
                print(f"💥 Server error: Status code {response.status_code}")
                break

        except RequestException as e:
            print(f"🛑 Connection Error: Is your FastAPI app running on port 8000? ({e})")
            break

    print("\n" + "=" * 75)
    accuracy = (total_passed / len(steps)) * 100
    print(f"📊 CONVERSATIONAL DATA PAYLOAD ACCURACY: {accuracy:.1f}% ({total_passed}/{len(steps)} Passed)")
    print("=" * 75)


if __name__ == "__main__":
    run_multi_chat_experiment()