"""Summarize cloud billing CSV files without sending data anywhere."""

import argparse
import csv
import json
import sys
from collections import defaultdict
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path


FIELDS = ("date", "provider", "service", "currency", "cost")


def summarize(stream, group_by="service"):
    """Return monthly totals, keeping currencies separate."""
    if group_by not in ("service", "provider"):
        raise ValueError("group_by must be service or provider")
    reader = csv.DictReader(stream)
    if not reader.fieldnames or not set(FIELDS).issubset(reader.fieldnames):
        raise ValueError("CSV must contain: " + ", ".join(FIELDS))
    totals = defaultdict(Decimal)
    for row in reader:
        try:
            day = date.fromisoformat((row["date"] or "").strip())
            provider = (row["provider"] or "").strip()
            service = (row["service"] or "").strip()
            currency = (row["currency"] or "").strip().upper()
            cost = Decimal((row["cost"] or "").strip())
            if not provider or not service or len(currency) != 3 or not currency.isalpha():
                raise ValueError("provider, service and three-letter currency are required")
            if not cost.is_finite():
                raise ValueError("cost must be finite")
        except (ValueError, InvalidOperation) as exc:
            raise ValueError(f"Invalid CSV row {reader.line_num}: {exc}") from exc
        label = service if group_by == "service" else provider
        totals[(day.strftime("%Y-%m"), currency, label)] += cost
    return [
        {"month": month, "currency": currency, group_by: label, "cost": format(cost, "f")}
        for (month, currency, label), cost in sorted(totals.items())
    ]


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", type=Path, help="Billing CSV file")
    parser.add_argument("--group-by", choices=("service", "provider"), default="service")
    args = parser.parse_args(argv)
    try:
        with args.csv_file.open(encoding="utf-8-sig", newline="") as stream:
            results = summarize(stream, args.group_by)
    except (OSError, ValueError, csv.Error) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    print(json.dumps(results, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
