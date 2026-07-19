from abc import ABC , abstractmethod
from models import Transaction

class TransactionRepository(ABC):

    @abstractmethod
    def add(self, transaction: Transaction) -> int:
        pass

    @abstractmethod
    def get_all(self) -> list[Transaction]:
        pass

    @abstractmethod
    def delete(self, transaction_id: int) -> None:
        pass
    
    @abstractmethod
    def update(self, transaction: Transaction) -> None:
        pass