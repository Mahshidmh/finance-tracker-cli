class TransactionNotFoundError(Exception):
    """Exception raised when a transaction is not found."""
    def __init__(self, transaction_id):
        self.transaction_id = transaction_id