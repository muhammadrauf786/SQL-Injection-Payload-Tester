# SQL Injection Payload Tester: Mock Payloads, Honest Limits

A small Python teaching mock that runs five classic SQL injection payloads against a local function pretending to be a vulnerable endpoint, then optionally asks a model to label each canned response. It sends no network requests and touches no database. Test only systems you own or are authorised to test, and never point payload lists at production or third party systems.

Full write-up: https://muhammadrauf.com/sql-injection-tester-python-mock-payloads/

## Honest scope, read first

Verified on 2026-12-27 by running the tool and probing the mock directly: three case sensitive substring checks decide every verdict. Lowercase or 1=1, union select, and drop return invalid credentials, although real SQL keywords are case insensitive. A harmless sentence containing uppercase DROP returns the database error body. The admin quote comment payload, the textbook authentication bypass, returns invalid credentials because no branch looks for comment sequences. Combined payloads return whichever branch is checked first. There is no URL input, passing one exits two, the run exits zero even when four payloads supposedly succeed, banner lines print before JSON, and the report drops the response body. Payload and body reach the model prompt verbatim with no untrusted data boundary. Empty model choices and empty content become AI Error strings. Live model behaviour was not verified; fake replies forced those failures.

## Features

- Five classic payloads: OR 1=1, admin comment, stacked DROP, UNION SELECT, quoted comparison
- Local mock endpoint with three canned response shapes
- Optional model triage paragraph per payload
- JSON report after console banners
- One unit test covering success, error, and normal user responses

## Installation

```bash
git clone https://github.com/muhammadrauf786/SQL-Injection-Payload-Tester.git
cd SQL-Injection-Payload-Tester
pip install -r requirements.txt
python src/sqli_tester.py
```

Python 3.9 or newer. Set OPENAI_API_KEY only if you accept the prompt behaviour above.

## The real fix

1. Parameterized queries or prepared statements for every dynamic value.
2. Never concatenate user input into SQL text, including dynamic SQL inside stored procedures.
3. Allowlist mapping for table names, column names, and sort direction.
4. ORM safe path only, raw query escape hatches audited.
5. Least privilege database account, generic client errors, server side logging.
6. Test on staging with controls and boolean pairs, read only, with permission.

## Testing

```bash
python -m unittest discover -s tests -v
```

One test passes. Probes on 2026-12-27 verified lowercase misses, harmless DROP flagged, admin comment failing, branch order on combined payloads, URL flag exiting two, findings exiting zero, planted text reaching the model prompt verbatim, and empty model replies becoming AI Error strings.

## Limitations

- Mock only, no network, no database, no real endpoint mode
- Case sensitive substring verdicts, no SQL parsing, no control cases in the report
- Findings exit zero, banners before JSON, response body dropped
- Model triage labels invented evidence and receives unmarked untrusted text

## Contributing

See CONTRIBUTING.md. Controls, deterministic comparison, and honest labelling come before new payloads. Test only systems you own or are authorised to test.

## License

MIT License. See the `LICENSE` file for details. Copyright holder Shahzad Sial as stated in that file.

Maintainer: Muhammad Rauf. Related AI automation work: https://muhammadrauf.com/ai-solutions/
