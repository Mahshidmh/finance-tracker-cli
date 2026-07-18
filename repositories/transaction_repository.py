from abc import ABC , abstractmethod
from models import Transaction

class TransactionRepository(ABC):

    @abstractmethod
    def add(self, transaction: Transaction) -> None:
        pass

    @abstractmethod
    def get_all(self) -> list[Transaction]:
        pass