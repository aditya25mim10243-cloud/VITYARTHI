import datetime

class ExpenseTracker:
    """Manages expense records, calculations, and display."""
    def __init__(self):
        self.expenses = []

    def add_expense(self, description: str, amount: float):
        try:
            if amount <= 0:
                print("Amount must be positive.")
                return

            expense_record = {
                'date': datetime.date.today().strftime("%Y-%m-%d"),
                'description': description,
                'amount': amount
            }
            self.expenses.append(expense_record)
            print(f" Added: {description} (${amount:.2f})")
        except ValueError:
            print(" Invalid amount provided.")

    def view_expenses(self):
        """Prints all recorded expenses."""
        if not self.expenses:
            print("\n No expenses recorded yet")
            return

        print("\n--- Expense Report ---")
        for i, exp in enumerate(self.expenses, 1):
            print(f"{i}. [{exp['date']}] {exp['description']:<20} | ${exp['amount']:>8.2f}")
        print("----------------------")

    def calculate_total(self):
        """Calculates and prints the total sum of all expenses."""
        total = sum(exp['amount'] for exp in self.expenses)
        print(f"\nTotal Expenses: ${total:.2f}")
        return total

    def delete_expense(self, index: int):
        if not self.expenses:
            print("No expenses to delete.")
            return

        # Convert 1-based index (user input) to 0-based index (list index)
        list_index = index - 1

        try:
            if 0 <= list_index < len(self.expenses):
                deleted_expense = self.expenses.pop(list_index)
                print(f" Successfully deleted expense #{index}: {deleted_expense['description']} (${deleted_expense['amount']:.2f})")
            else:
                print(f" Invalid expense number: {index}. Please choose a number between 1 and {len(self.expenses)}.")
        except Exception as e:
            print(f" An error occurred during deletion: {e}")

# main user interface code:

if __name__ == "__main__":
    tracker = ExpenseTracker()

    print("Welcome to a Pocket Expense Tracker")
    tracker.add_expense("Coffee", 4.50)
    tracker.add_expense("Lunch with client", 25.00)

    # interactive menu
    while True:
        print("\nActions: (1) Add, (2) View, (3) Total, (4) Delete, (5) Exit")
        choice = input("Enter action number: ").strip()

        if choice == '1':
            desc = input("Enter description: ").strip()

            if not desc:
                print("Description cannot be empty.")
                continue

            try:
                amt = float(input("Enter amount ($): "))
                tracker.add_expense(desc, amt)
            except ValueError:
                print("Invalid input, Please enter a number for the amount")

        elif choice == '2':
            tracker.view_expenses()

        elif choice == '3':
            tracker.calculate_total()
        
        elif choice == '4':
            tracker.view_expenses() 
            if not tracker.expenses:
                continue

            try:
                index_to_delete = int(input("Enter the number of the expense to delete: ").strip())
                tracker.delete_expense(index_to_delete)
            except ValueError:
                print("Invalid input, Please enter a whole number for the expense to delete.")

        elif choice == '5':
            print("Goodbye. Thank you for tracking your spending")
            break

        else:
            print("Invalid choice, Please enter 1, 2, 3, 4, or 5")