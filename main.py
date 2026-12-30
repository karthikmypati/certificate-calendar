"""Sort certificate inventory by remaining calendar days. List expired certificates and renewals due within an inclusive planning horizon, using supplied ISO dates."""
import argparse
import json
import sys
from pathlib import Path
from datetime import date


def analyze(data):
    """Process a decoded JSON value and return a JSON-compatible result."""
    today = date.fromisoformat(data["today"])
    due = []
    for name, expiry in data["expires"].items():
        days = (date.fromisoformat(expiry) - today).days
        if days <= data["horizon"]:
            due.append({"service": name, "days": days, "state": "expired" if days < 0 else "due"})
    return sorted(due, key=lambda x: (x["days"], x["service"]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", default=Path(__file__).with_name("example.json"),
                        help="JSON input path, or - to read standard input")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf-8-sig")
        result = analyze(json.loads(raw))
        print(json.dumps(result, indent=2, allow_nan=False))
    except (OSError, ValueError, TypeError, LookupError, ArithmeticError, AttributeError) as exc:
        parser.error(f"Check the input file and field types ({type(exc).__name__})")


if __name__ == "__main__":
    main()
