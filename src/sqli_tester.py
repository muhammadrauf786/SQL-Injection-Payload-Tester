import argparse
import json
import os
import sys

try:
    import openai
except ImportError:
    openai = None

SQLI_PAYLOADS = [
    "' OR 1=1 --",
    "admin' --",
    "1'; DROP TABLE users--",
    "' UNION SELECT username, password FROM admins--",
    "1 OR '1'='1"
]

def mock_endpoint_response(payload: str) -> dict:
    """Simulates a vulnerable backend endpoint."""
    if "OR 1=1" in payload or "OR '1'='1" in payload:
        return {"status": 200, "body": "[{\"id\": 1, \"user\": \"admin\"}, {\"id\": 2, \"user\": \"guest\"}]"}
    if "UNION SELECT" in payload:
        return {"status": 200, "body": "[{\"username\": \"admin\", \"password\": \"hash123\"}]"}
    if "DROP" in payload:
        return {"status": 500, "body": "Database error: Cannot drop table users. Permission denied."}
    return {"status": 401, "body": "Invalid credentials"}

def ai_triage_response(payload: str, response: dict) -> str:
    if not openai:
        return "OpenAI not installed. Triage skipped."
        
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return "OPENAI_API_KEY not set. Triage skipped."

    openai.api_key = api_key
    
    prompt = f"""You are an AppSec tester.
I sent the following SQL injection payload to an endpoint:
Payload: {payload}
Response Status: {response['status']}
Response Body: {response['body']}

Did the payload successfully exploit the endpoint? State whether it resulted in a bypass/data leak, a database error leak, or if it failed. Answer in 1-2 sentences.
"""
    
    try:
        completion = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a web security analyzer."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=60
        )
        return completion.choices[0].message.content.strip()
    except Exception as e:
        return f"AI Error: {str(e)}"

def main():
    parser = argparse.ArgumentParser(description="SQL Injection Payload Tester (Educational/Mock)")
    args = parser.parse_args()

    results = []
    print("[*] Starting SQLi tests against mock endpoint...\n")
    
    for payload in SQLI_PAYLOADS:
        print(f"Testing Payload: {payload}")
        response = mock_endpoint_response(payload)
        triage = ai_triage_response(payload, response)
        
        results.append({
            "payload": payload,
            "mock_response_status": response['status'],
            "ai_triage": triage
        })

    print("\n--- SQLi Test Report ---")
    print(json.dumps(results, indent=2))

if __name__ == "__main__":
    main()
