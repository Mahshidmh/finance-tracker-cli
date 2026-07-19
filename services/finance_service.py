from repositories import TransactionRepository
from models import Transaction, TransactionType

class FinanceService:
    def __init__(self, repository : TransactionRepository):
        self.repository = repository

    def add_transaction(self, transaction: Transaction) -> int:
        return self.repository.add(transaction)

    def get_summary(self) -> dict[str, float]:
        transactions = self.repository.get_all()
        total_income = sum(
            transaction.amount for transaction in transactions
            if transaction.transaction_type == TransactionType.INCOME
        )
        total_expense = sum(
            transaction.amount for transaction in transactions
            if transaction.transaction_type == TransactionType.EXPENSE
        )
        balance = total_income - total_expense

        return {
            "total_income": total_income,
            "total_expense": total_expense,
            "balance": balance
        }
    def get_transactions(self) -> list[Transaction]:
        return self.repository.get_all()
    
    def delete_transaction(self, transaction_id: int) -> None:
        self.repository.delete(transaction_id)

    def update_transaction(self, transaction: Transaction) -> None:
        self.repository.update(transaction)

        