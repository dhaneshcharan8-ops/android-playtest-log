# Android Playtest Log

An offline checklist and a no-dependencies Python CLI for summarizing manual Android game tests across builds and devices. Record each test in a spreadsheet or text editor, save a UTF-8 CSV, and get one Markdown table plus a separate list of failures and blockers.

## Quick start

Requires Python 3.9+. No Android SDK or package installation is needed to run the reporter.

```sh
python3 playtest.py demo.csv
python3 playtest.py demo.csv -o local-report.md
python3 -m unittest -v
```

See [the sample report](demo-report.md) before starting. Use [the checklist](CHECKLIST.md) to pick cases, and copy [the starter CSV](template.csv) to a private location before recording actual results.

## CSV columns

| Column | What to enter |
|---|---|
| `build` | Game build identifier, such as `0.2.0-alpha` |
| `device` | Generic model or test-device alias; no serial numbers |
| `android` | OS version, such as `14` |
| `check` | Stable check identifier from the checklist, such as `INPUT-01` |
| `status` | `pass`, `fail`, `blocked` or `skipped` (case-insensitive) |
| `notes` | Optional concise explanation, using the CSV quoting rules for commas |

Use one row per build, device alias, Android version and check. Duplicate rows are rejected. Record retests in a separate CSV or give the new build a distinct label. Include all six headers; do not leave a required cell blank. The tool accepts comma-separated, UTF-8 spreadsheets with or without a byte-order mark (BOM).

Exit status is 0 for a valid report and 2 for invalid input or an I/O error. With `--strict`, status 1 means at least one check failed or was blocked; the report is still produced. Output file paths must not already exist, to prevent accidentally overwriting a log.

## Limits and privacy

This does not install or run a game, inspect a device or determine release readiness. A report reflects only the checks you record. All examples are invented. Keep real logs, recordings and personal data out of public repos. Use anonymous aliases, and redact names and IDs from screenshots and notes before sharing.

## License

[MIT](LICENSE)
