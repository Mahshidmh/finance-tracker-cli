from models import Transaction
from repositories import TransactionRepository

class MemoryTransactionRepository(TransactionRepository):
    def __init__(self):
        self.transactions : list[Transaction] = []

    def add(self, transaction: Transaction) -> None:
        self.transactions.append(transaction)

    def get_all(self) -> list[Transaction]:
        return self.transactions