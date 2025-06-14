# SQL Injection Payload Tester

![License](https://img.shields.io/badge/license-MIT-blue.svg)

## White-Hat Educational Disclaimer
This tool is strictly designed for **educational** and **authorized QA testing** purposes. It operates exclusively against mock endpoints to demonstrate how SQL Injection vulnerabilities occur and how LLMs can classify them. DO NOT use this tool against any live infrastructure or endpoints you do not explicitly own and have permission to test.

## Description
The SQL Injection Payload Tester simulates sending a list of common SQLi payloads (like `' OR 1=1 --`) to a mock vulnerable API. It captures the mock response and uses OpenAI to analyze whether the payload successfully bypassed authentication or caused a database error, effectively classifying the vulnerability level.

## Features
- **Mock Exploitation:** Safely simulates SQL injection attempts locally.
- **Payload Dictionary:** Includes a predefined list of classic SQLi vectors.
- **AI Triage:** Evaluates the response to see if data was dumped or an error was leaked.

## Setup
1. `pip install -r requirements.txt`
2. Set your `OPENAI_API_KEY` in your environment.

## Usage
Run the simulated tester:
```bash
python src/sqli_tester.py
```
