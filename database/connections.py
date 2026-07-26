import os

import psycopg2
from dotenv import load_dotenv
from psycopg2 import OperationalError

from utils.exceptions import (
    DatabaseConfigurationError,
    DatabaseConnectionError,
)


load_dotenv()


def get_connection():

    required_variables = [
        "DB_NAME",
        "DB_USER",
        "DB_PASSWORD",
        "DB_HOST",
        "DB_PORT",
    ]

    missing_variables = [
        var for var in required_variables
        if not os.getenv(var)
    ]

    if missing_variables:
        raise DatabaseConfigurationError(
            "Missing database configuration: "
            + ", ".join(missing_variables)
        )

    try:
        return psycopg2.connect(
            dbname=os.getenv("DB_NAME"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            host=os.getenv("DB_HOST"),
            port=os.getenv("DB_PORT"),
        )

    except OperationalError as error:
        raise DatabaseConnectionError(
            "Could not connect to PostgreSQL."
        ) from error
