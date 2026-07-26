from repositories.postgres_transaction_repository import (
    PostgresTransactionRepository
)

from services import FinanceService
from cli.menu import run_menu
from database.init_db import initialize_database


def main():

    initialize_database()

    repository = PostgresTransactionRepository()
    service = FinanceService(repository)

    run_menu(service)


if __name__ == "__main__":
    main()
