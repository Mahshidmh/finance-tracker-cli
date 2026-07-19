from enum import Enum

class TransactionType(Enum):
    INCOME = "income"
    EXPENSE = "expense"

class Transaction:
    def __init__(
        self,
        amount: float,
        category: str,
        transaction_type: TransactionType,
        transaction_id: int | None = None
    ):
        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")
        if not category:
            raise ValueError("Category cannot be empty.")
        if not isinstance(transaction_type, TransactionType):
            raise ValueError("Invalid transaction type. Must be 'income' or 'expense'.")
        
        self.transaction_id = transaction_id
        self.amount = amount
        self.category = category
        self.transaction_type = transaction_type

    def __str__(self) -> str:
        
        return (
            f"ID: {self.transaction_id} | " 
            f"${self.amount} | "
            f"{self.category} | "
            f"{self.transaction_type.value}"
        )
    
