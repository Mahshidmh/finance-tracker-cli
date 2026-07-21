from models import Transaction
from repositories import TransactionRepository
from utils.exceptions import TransactionNotFoundError


class MemoryTransactionRepository(TransactionRepository):
    def __init__(self):
        self.transactions: list[Transaction] = []

    def add(self, transaction: Transaction) -> int:
        new_id = len(self.transactions) + 1
        transaction.transaction_id = new_id
        self.transactions.append(transaction)
        return new_id

    def get_all(self) -> list[Transaction]:
        return self.transactions

    def delete(self, transaction_id: int) -> None:
        for transaction in self.transactions:
            if transaction.transaction_id == transaction_id:
                self.transactions.remove(transaction)
                return

        raise TransactionNotFoundError(
            f"Transaction with ID {transaction_id} not found."
        )

    def update(self, transaction: Transaction) -> None:
        for index, existing_transaction in enumerate(self.transactions):
            if existing_transaction.transaction_id == transaction.transaction_id:
                self.transactions[index] = transaction
                return

        raise TransactionNotFoundError(
            f"Transaction with ID {transaction.transaction_id} not found."
        )