"""Summarize Android playtest records; no third-party dependencies."""
import argparse
import csv
import html
import sys
from collections import Counter
from pathlib import Path

FIELDS = ("build", "device", "android", "check", "status", "notes")
STATUSES = ("pass", "fail", "blocked", "skipped")
REQUIRED = set(FIELDS) - {"notes"}


def read_rows(path):
    with path.open(encoding="utf-8-sig", newline="") as source:
        reader = csv.DictReader(source, strict=True)
        fields = reader.fieldnames or []
        if len(fields) != len(set(fields)) or set(fields) != set(FIELDS):
            raise ValueError(f"{path}: expected one of each header: {','.join(FIELDS)}")
        seen = set()
        rows = []
        for row in reader:
            loc = f"{path}:{reader.line_num}"
            if None in row or None in row.values():
                raise ValueError(f"{loc}: wrong number of columns")
            row = {key: value.strip() for key, value in row.items()}
            if any(not row[key] for key in REQUIRED):
                raise ValueError(f"{loc}: required cell is blank")
            row["status"] = row["status"].lower()
            if row["status"] not in STATUSES:
                raise ValueError(f"{loc}: invalid status {row['status']!r}; use {', '.join(STATUSES)}")
            key = tuple(row[name] for name in ("build", "device", "android", "check"))
            if key in seen:
                raise ValueError(f"{loc}: duplicate check for this build/device/Android")
            seen.add(key)
            rows.append(row)
        if not rows:
            raise ValueError(f"{path}: no results")
        return rows


def cell(value):
    """Render data as plain table text, not Markdown or embedded HTML."""
    value = " ".join(value.split())
    safe = html.escape(value, quote=False)
    return "".join({c: f"&#{ord(c)};" for c in "\\|`*_[]!~"}.get(c, c) for c in safe)


def report(rows):
    totals = Counter(row["status"] for row in rows)
    groups = {}
    for row in rows:
        groups.setdefault((row["build"], row["device"], row["android"]), Counter())[row["status"]] += 1
    lines = [
        "# Android playtest report", "",
        f"{len(rows)} recorded checks. These are manual results, not a certification.", "",
        "| Build | Device | Android | Pass | Fail | Blocked | Skipped |",
        "|---|---|---|---:|---:|---:|---:|",
    ]
    for (build, device, android), counts in sorted(groups.items()):
        cells = [cell(build), cell(device), cell(android)] + [str(counts[s]) for s in STATUSES]
        lines.append("| " + " | ".join(cells) + " |")
    lines += [
        "| **Total** | | | " + " | ".join(str(totals[s]) for s in STATUSES) + " |",
        "", "## Needs follow-up", "",
    ]
    attention = [r for r in rows if r["status"] in ("fail", "blocked")]
    if not attention:
        lines.append("No failed or blocked results were recorded.")
    else:
        lines += ["| Build | Device | Android | Check | Status | Notes |", "|---|---|---|---|---|---|"]
        for row in sorted(attention, key=lambda r: (r["build"], r["device"], r["android"], r["check"])):
            lines.append("| " + " | ".join(cell(row[c]) or "—" for c in FIELDS) + " |")
    return "\n".join(lines) + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path, help="UTF-8 playtest CSV")
    parser.add_argument("-o", "--output", type=Path, help="write report to a new file (default: screen)")
    parser.add_argument("--strict", action="store_true", help="return 1 when any result is failed or blocked")
    args = parser.parse_args(argv)
    try:
        rows = read_rows(args.csv)
        output = report(rows)
        if args.output:
            with args.output.open("x", encoding="utf-8", newline="\n") as sink:
                sink.write(output)
        else:
            print(output, end="")
    except (ValueError, csv.Error, OSError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    return int(args.strict and any(row["status"] in ("fail", "blocked") for row in rows))


if __name__ == "__main__":
    sys.exit(main())
