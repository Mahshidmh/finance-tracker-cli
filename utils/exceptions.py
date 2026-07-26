class TransactionNotFoundError(Exception):
    """Exception raised when a transaction is not found."""

    def __init__(self, transaction_id):
        self.transaction_id = transaction_id
        super().__init__(
            f"Transaction with ID {transaction_id} was not found."
        )


class DatabaseConfigurationError(Exception):
    """Exception raised when database configuration is missing or invalid."""

    pass


class DatabaseConnectionError(Exception):
    """Exception raised when the application cannot connect to PostgreSQL."""

    pass
