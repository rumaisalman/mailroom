# mailroom.py - reads the real subscriber list, data/subscribers.csv.
# Run it with:
#   uv run python mailroom.py subscribers --since-days 30 --run-date 2026-11-20
#   uv run python mailroom.py next-send --run-date 2026-11-20
# Leave out --run-date to use today's date.
#
# test_mailroom.py tests the functions in this file (run: uv run pytest).

import argparse
from datetime import date, timedelta

SUBSCRIBERS_PATH = "data/subscribers.csv"


def read_file(path: str) -> str:
    # NEW (lesson 13.8): open the file, read all of it into one string, close it.
    with open(path, encoding="utf-8") as file:
        text = file.read()
    return text


def to_rows(text: str) -> list[list[str]]:
    # NEW: .splitlines() cuts the text into one string per line.
    lines = text.splitlines()
    # Skip line 0, the header (first_name,last_name,email,...).
    data_lines = lines[1:]
    # NEW: .split(",") cuts one line into its fields.
    return [line.split(",") for line in data_lines]


def count_group(rows: list[list[str]], group: str) -> int:
    count = 0
    for row in rows:
        # Column 3 is "group".
        if row[3] == group:
            count += 1
    return count


def count_emails(rows: list[list[str]]) -> int:
    count = 0
    for row in rows:
        # Column 2 is "email". An empty string means no email.
        if row[2] != "":
            count += 1
    return count


def count_joined_since(rows: list[list[str]], run_date: str, days: int) -> int:
    # The run date is passed in. This function never reads today's date.
    run = date.fromisoformat(run_date)
    cutoff = run - timedelta(days=days)
    count = 0
    for row in rows:
        # Column 4 is "joined_on".
        joined_on = date.fromisoformat(row[4])
        # On or after the cutoff, and not after the run date.
        if joined_on >= cutoff and joined_on <= run:
            count += 1
    return count


def next_send_date(run_date: str) -> str:
    # The first Monday of the month after the run date.
    run = date.fromisoformat(run_date)
    # Day 1 of the next month. December has no month 13, so it goes to January next year.
    if run.month == 12:
        day = date(run.year + 1, 1, 1)
    else:
        day = date(run.year, run.month + 1, 1)
    # Step forward one day until it is a Monday (0).
    while day.weekday() != 0:
        day = day + timedelta(days=1)
    return day.isoformat()


def main() -> None:
    # The command line: two commands, each with its own options.
    parser = argparse.ArgumentParser()
    commands = parser.add_subparsers(dest="command", required=True)

    subscribers = commands.add_parser("subscribers")
    subscribers.add_argument("--since-days", type=int, default=30)
    subscribers.add_argument("--run-date", default=None)

    next_send = commands.add_parser("next-send")
    next_send.add_argument("--run-date", default=None)

    args = parser.parse_args()

    # The only place that reads today's date: when --run-date is not given.
    # The "or" default trick: None is falsy, so today's date is used instead.
    run_date: str = args.run_date or date.today().isoformat()

    if args.command == "subscribers":
        text = read_file(SUBSCRIBERS_PATH)
        rows = to_rows(text)
        since_days: int = args.since_days
        print("Subscribers:", len(rows))
        print("Daily drinkers:", count_group(rows, "daily-drinkers"))
        print("Emails:", count_emails(rows))
        print(
            "Joined in the last",
            since_days,
            "days before",
            run_date + ":",
            count_joined_since(rows, run_date, since_days),
        )
    else:
        print("Next send:", next_send_date(run_date))


if __name__ == "__main__":
    main()
