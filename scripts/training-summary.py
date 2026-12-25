#!/usr/bin/env python3
"""Starter learning template: summarise a sample IT training plan tracker.

Usage:
    python3 scripts/training-summary.py it-training-plan-template.csv
"""
import csv
import sys
from collections import Counter


def main(path):
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    print(f"Total sample sessions: {len(rows)}")
    print("By category:", dict(Counter(r["category"] for r in rows)))
    print("By audience:", dict(Counter(r["audience"] for r in rows)))
    print("By status:", dict(Counter(r["status"] for r in rows)))
    total_min = sum(int(r["duration_min"]) for r in rows)
    print(f"Total planned minutes: {total_min}")
    pending = [r for r in rows if r["status"].lower() != "done"]
    print(f"Not done yet: {len(pending)}")
    for r in pending:
        print(f"  {r['session_id']} [{r['category']}] {r['status']} - {r['topic_sample']}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "it-training-plan-template.csv")
