from datetime import UTC, datetime, timedelta

from fastapi.testclient import TestClient

from jotter.web import relative_date

NOW = datetime(2026, 12, 1, 12, 0, 0, tzinfo=UTC)


def ago(**delta: float) -> str:
    return (NOW - timedelta(**delta)).isoformat()


def test_under_a_minute_is_just_now() -> None:
    assert relative_date(ago(seconds=0), NOW) == "just now"
    assert relative_date(ago(seconds=59), NOW) == "just now"


def test_minutes() -> None:
    assert relative_date(ago(minutes=1), NOW) == "1 minute ago"
    assert relative_date(ago(minutes=5), NOW) == "5 minutes ago"
    assert relative_date(ago(seconds=3599), NOW) == "59 minutes ago"


def test_hours() -> None:
    assert relative_date(ago(hours=1), NOW) == "1 hour ago"
    assert relative_date(ago(hours=3), NOW) == "3 hours ago"
    assert relative_date(ago(seconds=86399), NOW) == "23 hours ago"


def test_days() -> None:
    assert relative_date(ago(days=1), NOW) == "1 day ago"
    assert relative_date(ago(days=4), NOW) == "4 days ago"
    assert relative_date(ago(days=29), NOW) == "29 days ago"


def test_older_than_thirty_days_uses_nice_date() -> None:
    assert relative_date("2026-10-20T14:32:05+00:00", NOW) == "Oct 20, 2026"
    assert relative_date(ago(days=30), NOW) == "Nov 1, 2026"


def test_home_page_shows_relative_date_with_full_date_on_hover(client: TestClient) -> None:
    client.post("/new", data={"title": "Fresh idea", "body": "", "tags": ""})
    page = client.get("/").text
    assert "<time datetime=" in page
    assert 'title="' in page
    assert "just now" in page
