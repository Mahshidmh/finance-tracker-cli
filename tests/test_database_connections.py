import pytest

from database.connections import get_connection
from utils.exceptions import (
    DatabaseConfigurationError,
    DatabaseConnectionError,
)


def test_missing_database_configuration(monkeypatch):

    database_variables = [
        "DB_NAME",
        "DB_USER",
        "DB_PASSWORD",
        "DB_HOST",
        "DB_PORT",
    ]

    for variable in database_variables:
        monkeypatch.delenv(variable, raising=False)

    with pytest.raises(DatabaseConfigurationError):
        get_connection()


def test_database_connection_failure(monkeypatch):

    monkeypatch.setenv("DB_NAME", "finance_tracker")
    monkeypatch.setenv("DB_USER", "postgres")
    monkeypatch.setenv("DB_PASSWORD", "wrong_password")
    monkeypatch.setenv("DB_HOST", "localhost")
    monkeypatch.setenv("DB_PORT", "5432")

    with pytest.raises(DatabaseConnectionError):
        get_connection()
