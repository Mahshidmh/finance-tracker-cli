from models import TransactionType
from decimal import Decimal, InvalidOperation

def get_positive_decimal(prompt: str) -> decimal:
    while True:
        try:
            value = Decimal(input(prompt).strip())

            if value <= 0:
                print("Amount must be greater than zero.")
            else:
                return value
            
        except InvalidOperation:
            print("Invalid input. Please enter a valid number.")

def get_category(prompt: str) -> str:
    while True:
        category = input(prompt).strip()

        if not category:
            print("Category cannot be empty.")
        else:
            return category

def get_transaction_type(prompt: str) -> TransactionType:
    while True:
        transaction_type = input(prompt).strip().lower()
        try:
            return TransactionType(transaction_type)
        except ValueError:
            print("Type must be income or expense only!")

def get_positive_int(prompt: str) -> int:
    while True:
        try:
            value = int(input(prompt))

            if value <= 0:
                print("ID must be greater than zero.")
            else:
                return value
            
        except ValueError:
            print("Invalid input. Please enter a valid integer.")
