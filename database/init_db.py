from pathlib import Path

from database.connections import get_connection


def initialize_database() -> None:
    schema_path = Path(__file__).parent / "schema.sql"

    with open(schema_path, "r") as schema_file:
        schema = schema_file.read()

    connection = get_connection()

    try:
        with connection.cursor() as cursor:
            cursor.execute(schema)

        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()
