from repositories.postgres_transaction_repository import (
    PostgresTransactionRepository
)

from services import FinanceService
from cli.menu import run_menu
from database.init_db import initialize_database
from utils.exceptions import (
    DatabaseConfigurationError,
    DatabaseConnectionError,
)


def main():

    try:
        initialize_database()

    except DatabaseConfigurationError as error:
        print("\nDatabase configuration error.")
        print(error)
        print(
            "\nPlease check that your .env file exists "
            "and contains all required database variables."
        )
        return

    except DatabaseConnectionError:
        print("\nCould not connect to PostgreSQL.")
        print(
            "Please check that PostgreSQL is running "
            "and that your database credentials are correct."
        )
        return

    repository = PostgresTransactionRepository()
    service = FinanceService(repository)

    run_menu(service)


if __name__ == "__main__":
    main()
