# Contributing

Thanks for your interest in the SQL Injection Payload Tester.

## Setup

- Python 3.9 or newer
- pip install -r requirements.txt
- python -m unittest discover -s tests -v

## Process

- Open an issue first for verdict or payload changes.
- Keep the default mock only. Any real endpoint mode needs authorised target checks and read only controls.
- Add tests for lowercase payloads, harmless keyword text, combined payloads, and exit codes.
