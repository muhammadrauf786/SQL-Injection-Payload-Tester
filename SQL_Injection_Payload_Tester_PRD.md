# Product Requirements Document (PRD)

**Project Title:** SQL Injection Payload Tester
**Category:** Python - AI Security & Privacy Tools
**Target Audience:** QA Engineers, AppSec Testers.

## 1. Executive Summary & Objective
The SQL Injection Payload Tester simulates sending a list of common SQLi payloads (e.g., `' OR 1=1 --`, `UNION SELECT`) to a specified mock endpoint or function. It captures the response and uses OpenAI to determine if the payload successfully bypassed authentication or leaked data, generating a vulnerability report.

## 2. Core Features & Capabilities
- **Payload Generation:** Uses a hardcoded list of common SQLi payloads.
- **Mock Execution:** Simulates a vulnerable application endpoint responding to payloads.
- **AI Triage:** Evaluates the mock responses to determine if SQL syntax errors or data dumps occurred, classifying the vulnerability.
- **Reporting:** Outputs JSON report of vulnerable endpoints.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Key Libraries:** `openai`, `argparse`, `json`

### 3.1 Required Directory Structure
```text
SQL_Injection_Payload_Tester/
├── SQL_Injection_Payload_Tester_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   └── sqli_tester.py
└── tests/
    └── test_sqli_tester.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** Penetration testing tool format.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Initial setup for SQLi payload tester`.
  - **Commit 2:** Message: `Add payload dictionaries and mock request simulator`.
  - **Commit 3:** Message: `Integrate LLM validation of SQLi responses`.

## 5. Security & Edge Cases
- **Safety First:** This tool strictly operates on mock endpoints in its default state to prevent accidental live exploitation. The README must include a strong White-Hat Educational Disclaimer.
