
import json
import re


import httpx

BASE_URL = "http://127.0.0.1:8000"

with open("eval_dataset.json", encoding="utf-8") as f:
    test_cases = json.load(f)

results = []

for test in test_cases:
   endpoint = test["endpoint"]
   question = test["question"]
   expected_answer = test["expected_answer_contains"]

   try:
        response = httpx.post(
            f"{BASE_URL}{endpoint}",
            json={"question": question},
            timeout=40,
        )

        if response.status_code == 200:
            passed = True

            answer = response.json().get("answer", "")

            normalized_answer = re.sub(r"[,]", "", answer)
            normalized_answer = re.sub(r"\s+", " ", normalized_answer).strip()

            for ans in expected_answer:
                normalized_expected = re.sub(r"[,]", "", ans)
                normalized_expected = re.sub(r"\s+", " ", normalized_expected).strip()

                if normalized_expected.lower() not in normalized_answer.lower():
                    passed = False
                    break

        results.append({
                    "question": question,
                    "passed": passed,
                    "answer": answer,
                    "status_code": response.status_code,
                })

   except Exception as e:
       raise e

total = len(results)
passed = sum(r["passed"] for r in results)
failed = total - passed

print("\n========== AGENT EVALUATION ==========")

for result in results:
    status = "PASS" if result["passed"] else "FAIL"

    print(f"\n[{status}] {result['question']}")
    print(f"Status Code: {result['status_code']}")
    print(f"Answer: {result['answer']}")

print("\n========== SUMMARY ==========")
print(f"Total Tests : {total}")
print(f"Passed     : {passed}")
print(f"Failed    : {failed}")
print(f"Pass Rate : {passed / total * 100:.2f}%")


        

            

