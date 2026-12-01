# checks.py - tests for the functions in mailroom.py.
# Run it with: uv run python checks.py
#
# The file has three parts, in this order:
#   1. Import - bring in the functions from mailroom.py.
#   2. Tests  - known-answer checks for those functions.
#   3. main() - runs the tests, then prints results for the real file.


# ============================================================
# 1. Import
# ============================================================

# NEW: import lets this file use functions written in another file.
# "from mailroom" means the file mailroom.py; the names after "import"
# are the functions to bring in.
from mailroom import count_emails, count_group, read_file, to_rows

# ============================================================
# 2. Tests
# ============================================================

# A tiny made-up CSV, small enough to work out the answers by hand.
SAMPLE_TEXT = (
    "first_name,last_name,email,group,joined_on,consent\n"
    "Ann,Lee,ann@example.com,daily-drinkers,2026-01-01,waitlist form\n"
    "Bo,Kim,,tea-curious,2026-01-02,waitlist form\n"
    "Cy,Ray,cy@example.com,daily-drinkers,2026-01-03,waitlist form\n"
)


def test_read_file_returns_str() -> None:
    text = read_file("data/subscribers.csv")
    # NEW: "is" checks that type(text) is exactly the str type.
    assert type(text) is str


def test_to_rows_skips_header() -> None:
    rows = to_rows(SAMPLE_TEXT)
    assert len(rows) == 3
    assert rows[0][0] == "Ann"


def test_to_rows_splits_fields() -> None:
    rows = to_rows(SAMPLE_TEXT)
    assert rows[0] == [
        "Ann",
        "Lee",
        "ann@example.com",
        "daily-drinkers",
        "2026-01-01",
        "waitlist form",
    ]


def test_count_group() -> None:
    rows = to_rows(SAMPLE_TEXT)
    assert count_group(rows, "daily-drinkers") == 2
    assert count_group(rows, "tea-curious") == 1
    assert count_group(rows, "gift-buyers") == 0


def test_count_emails_skips_empty() -> None:
    rows = to_rows(SAMPLE_TEXT)
    # Bo has an empty email, so only 2 of the 3 rows count.
    assert count_emails(rows) == 2


# ============================================================
# 3. main()
# ============================================================


def main() -> None:
    test_read_file_returns_str()
    test_to_rows_skips_header()
    test_to_rows_splits_fields()
    test_count_group()
    test_count_emails_skips_empty()
    print("All tests passed")

    text = read_file("data/subscribers.csv")
    print("Type of what read_file returns:", type(text))

    rows = to_rows(text)
    print("Daily drinkers:", count_group(rows, "daily-drinkers"))
    print("Emails:", count_emails(rows))


if __name__ == "__main__":
    main()
