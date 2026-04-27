from database import create_table
from tracker import add_expense, view_expenses, delete_expense, monthly_summary

def menu():
    print("\n==== Expense Tracker ====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Delete Expense")
    print("4. Monthly Summary")
    print("5. Exit")


def main():
    create_table()

    while True:
        menu()
        choice = input("Enter choice: ")

        if choice == "1":
            amount = float(input("Amount: "))
            category = input("Category (Food, Travel, etc): ")
            description = input("Description: ")
            add_expense(amount, category, description)

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            expense_id = int(input("Enter ID to delete: "))
            delete_expense(expense_id)

        elif choice == "4":
            monthly_summary()

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()