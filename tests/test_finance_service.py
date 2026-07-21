import pytest

from services import FinanceService
from repositories.memory_transaction_repository import MemoryTransactionRepository
from models import Transaction, TransactionType
from utils.exceptions import TransactionNotFoundError

def test_add_transaction():

    repository = MemoryTransactionRepository()
    service = FinanceService(repository)

    transaction = Transaction(
        amount = 100,
        category= "food",
        transaction_type= TransactionType.EXPENSE
    )
    service.add_transaction(transaction)
    transactions = service.get_transactions()

    assert len(transactions) == 1
    assert transactions[0].amount == 100

def test_get_summary():
    repository = MemoryTransactionRepository()
    service = FinanceService(repository)

    income = Transaction(
        amount= 100,
        category= "Salary",
        transaction_type= TransactionType.INCOME
    )
    expense = Transaction(
        amount= 50,
        category= "food",
        transaction_type= TransactionType.EXPENSE
    )

    service.add_transaction(income)
    service.add_transaction(expense)

    summary = service.get_summary()

    assert summary["total_income"] == 100
    assert summary["total_expense"] == 50
    assert summary["balance"] == 50

def test_delete_transaction():
    repository = MemoryTransactionRepository()
    service = FinanceService(repository)

    transaction = Transaction(
        amount= 100,
        category= "food",
        transaction_type= TransactionType.EXPENSE
    )
    transaction_id = service.add_transaction(transaction)
    
    service.delete_transaction(transaction_id)

    transactions = service.get_transactions()
    
    assert len(transactions) == 0

def test_update_transaction():
    repository = MemoryTransactionRepository()
    service = FinanceService(repository)

    transaction = Transaction(
        amount= 100,
        category= "food",
        transaction_type= TransactionType.EXPENSE
    )
    transaction_id = service.add_transaction(transaction)

    updated_transaction = Transaction(
        amount= 150,
        category= "debts",
        transaction_type= TransactionType.INCOME,
        transaction_id= transaction_id
    )
    service.update_transaction(updated_transaction)

    transactions = service.get_transactions()

    assert len(transactions) == 1
    assert transactions[0].amount == 150
    assert transactions[0].category == "debts"
    assert transactions[0].transaction_type == TransactionType.INCOME

    def test_delete_nonexistent_transaction():
        repository = MemoryTransactionRepository()
        service = FinanceService(repository)

        with pytest.raises(TransactionNotFoundError):
            service.delete_transaction(999)  # Assuming 999 is a non-existent ID

    def test_update_nonexistent_transaction():
        repository = MemoryTransactionRepository()
        service = FinanceService(repository)

        non_existent_transaction = Transaction(
            amount= 200,
            category= "entertainment",
            transaction_type= TransactionType.EXPENSE,
            transaction_id= 999  # Assuming 999 is a non-existent ID
        )

        with pytest.raises(TransactionNotFoundError):
            service.update_transaction(non_existent_transaction)
            










#how to run:
#python -m pytest tests/test_finance_service.py -v