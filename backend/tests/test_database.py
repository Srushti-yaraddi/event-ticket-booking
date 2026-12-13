

from app.database import Base, engine
import app.models


def test_database_engine_exists():
    assert engine is not None


def test_database_base_exists():
    assert Base is not None


def test_required_tables_exist():
    expected_tables = {"users", "events", "bookings"}

    actual_tables = set(Base.metadata.tables.keys())

    assert expected_tables.issubset(actual_tables)


def test_event_code_is_unique():
    event_table = Base.metadata.tables["events"]

    assert event_table.c.event_code.unique is True


def test_user_email_is_unique():
    user_table = Base.metadata.tables["users"]

    assert user_table.c.email.unique is True
