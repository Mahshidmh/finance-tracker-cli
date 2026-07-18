from repositories.memory_transaction_repository import MemoryTransactionRepository
from models import Transaction , TransactionType
from services import FinanceService
from repositories.transaction_repository import TransactionRepository
1
repository = MemoryTransactionRepository()
service = FinanceService(repository)

def create_transaction_from_input():
    while True:
        try:
            amount = float(input("Enter amount: "))
            if amount <= 0:
                print("Amount must be greater than zero.")
            else:
                break
        except ValueError:
            print("Invalid amount. Please enter a valid number.")

    
    while True:
        category = input("Enter category: ")
        if not category.strip():
            print("Category cannot be empty.")
        else:
            break
    while True:
        transaction_type = input("Enter type(income/expense): ").lower()
        try:
            transaction_type = TransactionType(transaction_type)
            break
        except ValueError:
            print("Type must be income or expense only!")

    return Transaction(
    amount ,
    category ,
    transaction_type
    )

#menu
menu = "1. Add Transaction \n" \
    "2. Show Transactions \n" \
    "3. Financial Summary \n" \
    "4. Exit \n"


while True:
    print(menu)

    choice = input("choice: ")

    if choice == "1":
        transaction = create_transaction_from_input()
        service.add_transaction(transaction)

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
        break
    else:
        print("Invalid choice! Try again!")

