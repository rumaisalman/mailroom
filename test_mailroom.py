# test_mailroom.py - tests for the functions in mailroom.py.
# Run them with: uv run pytest
#
# pytest finds every function whose name starts with test_ and runs it.
# Each test checks one behavior, and its name says which behavior.

from mailroom import (
    count_emails,
    count_group,
    count_joined_since,
    next_send_date,
    read_file,
    to_rows,
)

# A tiny made-up CSV, small enough to work out the answers by hand.
SAMPLE_TEXT = (
    "first_name,last_name,email,group,joined_on,consent\n"
    "Ann,Lee,ann@example.com,daily-drinkers,2026-01-01,waitlist form\n"
    "Bo,Kim,,tea-curious,2026-01-02,waitlist form\n"
    "Cy,Ray,cy@example.com,daily-drinkers,2026-01-03,waitlist form\n"
)


# ---- read_file ----


def test_read_file_returns_the_whole_file_as_one_str() -> None:
    text = read_file("data/subscribers.csv")
    assert type(text) is str


# ---- to_rows ----


def test_to_rows_skips_the_header_line() -> None:
    rows = to_rows(SAMPLE_TEXT)
    assert len(rows) == 3
    assert rows[0][0] == "Ann"


def test_to_rows_splits_each_line_into_fields() -> None:
    rows = to_rows(SAMPLE_TEXT)
    assert rows[0] == [
        "Ann",
        "Lee",
        "ann@example.com",
        "daily-drinkers",
        "2026-01-01",
        "waitlist form",
    ]


# ---- count_group ----


def test_count_group_counts_only_rows_in_that_group() -> None:
    rows = to_rows(SAMPLE_TEXT)
    assert count_group(rows, "daily-drinkers") == 2
    assert count_group(rows, "tea-curious") == 1


def test_count_group_gives_zero_for_a_group_with_no_rows() -> None:
    rows = to_rows(SAMPLE_TEXT)
    assert count_group(rows, "gift-buyers") == 0


# ---- count_emails ----


def test_count_emails_skips_an_empty_email() -> None:
    rows = to_rows(SAMPLE_TEXT)
    # Bo has an empty email, so only 2 of the 3 rows count.
    assert count_emails(rows) == 2


# ---- count_joined_since ----
# Dates are passed in as YYYY-MM-DD strings. The functions never read today's date.


def test_count_joined_since_gives_known_answer_for_real_file() -> None:
    rows = to_rows(read_file("data/subscribers.csv"))
    # Run date 2026-11-20, last 30 days: 7 subscribers.
    assert count_joined_since(rows, "2026-11-20", 30) == 7


def test_count_joined_since_counts_a_join_exactly_30_days_before() -> None:
    rows = [
        [
            "Edge",
            "Day",
            "edge@example.com",
            "tea-curious",
            "2026-10-21",
            "waitlist form",
        ],
    ]
    assert count_joined_since(rows, "2026-11-20", 30) == 1


def test_count_joined_since_skips_a_join_31_days_before() -> None:
    rows = [
        ["Old", "Day", "old@example.com", "tea-curious", "2026-10-20", "waitlist form"],
    ]
    assert count_joined_since(rows, "2026-11-20", 30) == 0


# ---- next_send_date ----


def test_next_send_date_is_the_first_monday_of_next_month() -> None:
    assert next_send_date("2026-11-20") == "2026-12-07"


def test_next_send_date_moves_december_into_next_year() -> None:
    assert next_send_date("2026-12-07") == "2027-01-04"


def test_next_send_date_is_the_1st_when_the_1st_is_a_monday() -> None:
    assert next_send_date("2027-01-20") == "2027-02-01"
