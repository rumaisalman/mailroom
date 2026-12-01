# mailroom.py - reads the real subscriber list, data/subscribers.csv.
# Run it with: uv run python mailroom.py
#
# These are the same four functions that checks.py tests.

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


def main() -> None:
    text = read_file(SUBSCRIBERS_PATH)
    rows = to_rows(text)

    print("Subscribers:", len(rows))
    print("Daily drinkers:", count_group(rows, "daily-drinkers"))
    print("Emails:", count_emails(rows))


if __name__ == "__main__":
    main()
