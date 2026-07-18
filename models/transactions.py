from enum import Enum

class TransactionType(Enum):
    INCOME = "income"
    EXPENSE = "expense"

class Transaction:
    def __init__(
        self,
        amount: float,
        category: str,
        transaction_type: TransactionType
    ):
        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")
        
        self.amount = amount
        self.category = category
        self.transaction_type = transaction_type
    def __str__(self) -> str:
        return (
            f"${self.amount} | "
            f"{self.category} | "
            f"{self.transaction_type.value}"
        )
    
