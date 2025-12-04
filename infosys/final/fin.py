# Initialize a single list to store all transactions
# Each transaction will be a dictionary: {'type': 'expense'/'income', 'category': '...', 'amount': X}
finance_data = []

def add_transaction(type, category, amount):
    """
    Adds a new transaction to the central finance_data list.
    """
    try:
        amount = float(amount)
    except ValueError:
        print("Invalid amount entered. Please use a number.")
        return

    if amount <= 0:
        print("Amount must be positive.")
        return

    transaction = {
        'type': type.lower(),
        'category': category,
        'amount': amount
    }
    finance_data.append(transaction)
    print(f"Added {type.capitalize()}: {category} ₹{amount:,.2f}")

def calculate_balance():
    """
    Calculates and returns the total income, total expense, and current balance.
    """
    total_income = sum(t['amount'] for t in finance_data if t['type'] == 'income')
    total_expense = sum(t['amount'] for t in finance_data if t['type'] == 'expense')
    balance = total_income - total_expense
    return total_income, total_expense, balance

def show_balance():
    """
    Displays the calculated financial summary.
    """
    total_income, total_expense, balance = calculate_balance()
    
    print("\n--- Financial Summary ---")
    print(f"Total Income:   ₹{total_income:,.2f}")
    print(f"Total Expenses: ₹{total_expense:,.2f}")
    print(f"Current Balance: ₹{balance:,.2f}")
    print("-------------------------\n")

def get_insights():
    """
    Provides financial insights based on total income and expenses.
    """
    total_income, total_expense, balance = calculate_balance()

    print("\n--- Financial Insights ---")
    if total_income == 0 and total_expense > 0:
        print("You have expenses but no recorded income. Time to find a source!")
    elif balance < 0:
        print("You are overspending! Your expenses exceed your income.")
    elif total_income > 0:
        spending_ratio = (total_expense / total_income) * 100
        print("We are within budget.")
        print(f"Your spending ratio is {spending_ratio:.2f}%.")
        if spending_ratio < 50:
            print("Excellent! You're saving a large portion of your income.")
        elif spending_ratio < 80:
            print("Good job! You have healthy spending habits.")
        else:
            print("Be careful! Spending is getting high.")
    else:
        print("No transactions recorded yet to provide insights.")
    print("--------------------------\n")

def run_assistant():
    """
    The main loop to run the assistant and handle user input.
    """
    while True:
        print("Options: 1-Add Expense, 2-Add Income, 3-Show Balance, 4-Insights, 5-Exit")
        choice = input("Enter option number: ")

        if choice == "1":
            category = input("Enter expense category: ")
            amount = input("Enter amount: ")
            add_transaction('expense', category, amount)

        elif choice == "2":
            source = input("Enter income source: ")
            amount = input("Enter amount: ")
            add_transaction('income', source, amount)

        elif choice == "3":
            show_balance()

        elif choice == "4":
            get_insights()

        elif choice == "5":
            print("Exiting Finance Assistant. Goodbye!")
            break

        else:
            print("Invalid option. Try again.")

# --- Main execution ---
print("Finance Assistant Starting...")

if __name__ == "__main__":
    run_assistant()
