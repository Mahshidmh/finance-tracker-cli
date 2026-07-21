import pytest
from models.transactions import Transaction, TransactionType


def test_transaction_rejects_negative_amount():
    with pytest.raises(ValueError):
        Transaction(
            amount = -100,
            category = "food",
            transaction_type= TransactionType.EXPENSE
        )

def test_transaction_creation():
    transaction = Transaction(
        amount= 100,
        category = "Salary",
        transaction_type= TransactionType.INCOME
    )
    assert transaction.amount == 100
    assert transaction.category == "Salary"
    assert transaction.transaction_type == TransactionType.INCOME
    assert transaction.transaction_id is None

#how to run it:
#in terminal of finance_tracker run this:
#python -m pytest tests/test_transaction.py -v
