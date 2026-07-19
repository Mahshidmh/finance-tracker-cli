from utils.input_helpers import get_category, get_positive_float, get_positive_int, get_transaction_type
from utils.exceptions import TransactionNotFoundError
from repositories.postgres_transaction_repository import PostgresTransactionRepository
from services import FinanceService
from models import Transaction

repository = PostgresTransactionRepository()
service = FinanceService(repository)

def create_transaction_from_input(transaction_id=None):

    amount = get_positive_float("Enter amount: ")
    category = get_category("Enter category: ")
    transaction_type = get_transaction_type("Enter type (income/expense): ")

    return Transaction(
        amount,
        category,
        transaction_type,
        transaction_id
   )

#menu
menu ="1. Add Transaction \n" \
    "2. Show Transactions \n" \
    "3. Financial Summary \n" \
    "4. Delete Transaction \n" \
    "5. Update Transaction \n" \
    "6. Exit \n"


while True:
    print(menu)

    choice = input("choice: ")

    if choice == "1":
        transaction = create_transaction_from_input()
        try:
            new_id = service.add_transaction(transaction)
            print(f"Transaction added successfully! ID: {new_id}")
        except Exception as e:
            print(f"Error adding transaction: {e}")

    elif choice == "2":
        transactions = service.get_transactions()
        if not transactions:
            print("No transactions yet!")
        else:
            for transaction in transactions:
                print(transaction)

    elif choice == "3":
        summary = service.get_summary()
        print(f"Total Income: ${summary['total_income']}")
        print(f"Total Expense: ${summary['total_expense']}")
        print(f"Balance: ${summary['balance']}")

    elif choice == "4":
        transaction_id = get_positive_int("Enter transaction ID to delete: ")
        
        try:
            service.delete_transaction(transaction_id)
            print("Transaction deleted successfully.")
        except TransactionNotFoundError:
            print("Transaction not found.")

    elif choice == "5":
        transaction_id = get_positive_int("Enter transaction ID to update: ")

        transaction = create_transaction_from_input(transaction_id)

        try:
            service.update_transaction(transaction)
            print("Transaction updated successfully.")
        except TransactionNotFoundError:
            print("Transaction not found.")

    elif choice == "6":
        break
    else:
        print("Invalid choice! Try again!")

