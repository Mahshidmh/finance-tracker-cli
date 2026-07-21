from repositories.postgres_transaction_repository import PostgresTransactionRepository
from models import Transaction, TransactionType


def test_add_transaction():
    repository = PostgresTransactionRepository()

    transaction = Transaction(
        amount = 100,
        category = "Test",
        transaction_type = TransactionType.EXPENSE
    )
    transaction_id = repository.add(transaction)
    
    assert transaction_id is not None
    assert isinstance(transaction_id, int)