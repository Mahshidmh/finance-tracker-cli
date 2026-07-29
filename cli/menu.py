from utils.input_helpers import get_category, get_positive_decimal, get_positive_int, get_transaction_type
from utils.exceptions import TransactionNotFoundError
from models import Transaction 

def pause():
    input("\nPress Enter to continue...")

def confirm_action(message):
    while True:
        choice = input(f"{message} (y/n): ").strip().lower()

        if choice in ("y", "yes"):
            return True

        if choice in ("n", "no"):
            return False

        print("Please enter 'y' or 'n'.")

def create_transaction_from_input(transaction_id=None):

    amount = get_positive_decimal("Enter amount: ")
    category = get_category("Enter category: ")
    transaction_type = get_transaction_type("Enter type (income/expense): ")

    return Transaction(
        amount,
        category,
        transaction_type,
        transaction_id
   )

def display_menu():
    print("\n" + "=" * 40)
    print("      Personal Finance Tracker")
    print("=" * 40)
    print("1. Add Transaction")
    print("2. Show Transactions")
    print("3. Financial Summary")
    print("4. Delete Transaction")
    print("5. Update Transaction")
    print("0. Exit")
    print("=" * 40)

def run_menu(service):


    while True:
        display_menu()

        choice = input("choice: ")

        if choice == "1":
            transaction = create_transaction_from_input()
            try:
                new_id = service.add_transaction(transaction)
                print(f"Transaction added successfully! ID: {new_id}")
                pause()
            except Exception as e:
                print(f"Error adding transaction: {e}")

        elif choice == "2":
            transactions = service.get_transactions()
            if not transactions:
                print("No transactions yet!")
                pause()
            else:
                for transaction in transactions:
                    print(transaction)
                pause()
        elif choice == "3":
            summary = service.get_summary()
            print(f"Total Income: ${summary['total_income']:.2f}")
            print(f"Total Expense: ${summary['total_expense']:.2f}")
            print(f"Balance: ${summary['balance']:.2f}")
            pause()
        elif choice == "4":
            transaction_id = get_positive_int("Enter transaction ID to delete: ")
            
            try:
                if confirm_action(
                    f"Are you sure you want to delete transaction {transaction_id}?"
                ):
                    service.delete_transaction(transaction_id)
                    print("Transaction deleted successfully.")
                else:
                    print("Deletion cancelled.")

                pause()
            except TransactionNotFoundError:
                print("Transaction not found.")
                pause()

        elif choice == "5":
            transaction_id = get_positive_int("Enter transaction ID to update: ")

            transaction = create_transaction_from_input(transaction_id)

            try:
                service.update_transaction(transaction)
                print("Transaction updated successfully.")
                pause()
            except TransactionNotFoundError:
                print("Transaction not found.")
                pause()
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice! Try again!")

