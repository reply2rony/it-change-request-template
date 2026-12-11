#!/usr/bin/env python3
"""Starter learning template: summarise an IT change request log CSV.

Usage:
    python3 scripts/change-summary.py it-change-request-template.csv
    python3 scripts/change-summary.py it-change-request-template.csv --as-of 2026-12-11

Reads a CSV with columns: change_id, title, category, requested_by,
requested_date, impact, risk, status, approver, planned_date,
completed_date, priority, note. Category must be one of: Server,
Network, Software, Security, Hardware, Process. Impact and risk must
be one of: Low, Medium, High. Status must be one of: Requested,
Approved, Scheduled, In Progress, Completed, Rejected. Priority must
be one of: High, Medium, Low. Prints the total changes, the counts by
status and by category, the changes planned but not completed as of
the reference date, the approved changes with no approver recorded,
and the high-risk changes still open. Sample data only; it is not a
production tool. Always verify the log against the real change record
before trusting it.
"""
import argparse
import csv
import datetime
import sys
from collections import defaultdict

VALID_CATEGORIES = ("Server", "Network", "Software", "Security",
                    "Hardware", "Process")
VALID_LEVELS = ("Low", "Medium", "High")
VALID_STATUSES = ("Requested", "Approved", "Scheduled", "In Progress",
                  "Completed", "Rejected")
VALID_PRIORITIES = ("High", "Medium", "Low")
OPEN_STATUSES = ("Requested", "Approved", "Scheduled", "In Progress")


def parse_date(text, line_no):
    if not text.strip():
        return None
    try:
        return datetime.date.fromisoformat(text)
    except ValueError:
        print(f"Line {line_no}: bad date {text!r} (expected YYYY-MM-DD)",
              file=sys.stderr)
        return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", help="Path to the change log CSV")
    parser.add_argument("--as-of", default=None,
                        help="Reference date YYYY-MM-DD (default: today)")
    args = parser.parse_args()

    if args.as_of:
        try:
            today = datetime.date.fromisoformat(args.as_of)
        except ValueError:
            print(f"Bad --as-of date {args.as_of!r} (expected YYYY-MM-DD)",
                  file=sys.stderr)
            return 2
    else:
        today = datetime.date.today()

    rows = []
    errors = []
    with open(args.csv_file, newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        expected = {"change_id", "title", "category", "requested_by",
                    "requested_date", "impact", "risk", "status",
                    "approver", "planned_date", "completed_date",
                    "priority", "note"}
        if set(reader.fieldnames or []) != expected:
            print(f"Unexpected columns: {reader.fieldnames}", file=sys.stderr)
            print(f"Expected: {sorted(expected)}", file=sys.stderr)
            return 2
        for line_no, row in enumerate(reader, start=2):
            if row["category"] not in VALID_CATEGORIES:
                errors.append(f"Line {line_no}: bad category {row['category']!r}")
            if row["impact"] not in VALID_LEVELS:
                errors.append(f"Line {line_no}: bad impact {row['impact']!r}")
            if row["risk"] not in VALID_LEVELS:
                errors.append(f"Line {line_no}: bad risk {row['risk']!r}")
            if row["status"] not in VALID_STATUSES:
                errors.append(f"Line {line_no}: bad status {row['status']!r}")
            if row["priority"] not in VALID_PRIORITIES:
                errors.append(f"Line {line_no}: bad priority {row['priority']!r}")
            row["_planned"] = parse_date(row["planned_date"], line_no)
            rows.append(row)

    if errors:
        print("Problems found:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    total = len(rows)
    by_status = defaultdict(int)
    by_category = defaultdict(int)
    for row in rows:
        by_status[row["status"]] += 1
        by_category[row["category"]] += 1

    overdue = [r for r in rows
               if r["status"] in OPEN_STATUSES
               and r["_planned"] and r["_planned"] < today]
    no_approver = [r for r in rows
                   if r["status"] in ("Approved", "Scheduled", "In Progress")
                   and not r["approver"].strip()]
    high_risk_open = [r for r in rows
                      if r["status"] in OPEN_STATUSES
                      and (r["risk"] == "High" or r["impact"] == "High")]

    print(f"IT change request summary (as of {today})")
    print(f"Total changes: {total}")
    print("By status:")
    for status in VALID_STATUSES:
        print(f"  {status}: {by_status[status]}")
    print("By category:")
    for category in VALID_CATEGORIES:
        print(f"  {category}: {by_category[category]}")
    print(f"Open changes past their planned date: {len(overdue)}")
    for r in overdue:
        print(f"  {r['change_id']} — {r['title']} (planned {r['planned_date']}, "
              f"status {r['status']}, {r['priority']} priority)")
    print(f"Approved/scheduled changes with no approver recorded: {len(no_approver)}")
    for r in no_approver:
        print(f"  {r['change_id']} — {r['title']} ({r['status']})")
    print(f"Open high-impact or high-risk changes: {len(high_risk_open)}")
    for r in high_risk_open:
        print(f"  {r['change_id']} — {r['title']} (impact {r['impact']}, "
              f"risk {r['risk']}, status {r['status']})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
