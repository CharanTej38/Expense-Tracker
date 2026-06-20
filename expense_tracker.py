from expense import Expense
import calendar
import datetime


def main():
    print("🎯 Welcome to the Expense Tracker!")
    expense_file_path = "expenses.csv"
    budget = 20000.00
    
    #Make user input for expense details
    expense = get_expense_details()
    
    #Write the expense details to a file
    save_expense_to_file(expense, expense_file_path)

    #Read the file and summarize the expenses by category
    summarize_expenses(expense_file_path, budget)


def get_expense_details():
    print("Please enter the expense details:")
    expense_name = input("Enter the expense name: ")
    expense_amount = float(input("Enter the expense amount: "))
    
    expense_categories = ["🍟 Food", "🏠 Home", "💼 Work", "🎉 Entertainment", "Other"]
    while True:
        print("Select the expense category:")
        for i, category in enumerate(expense_categories):
            print(f"{i+1}. {category}")
        value_range = range(1, len(expense_categories) + 1) 
        category_choice = int(input(f"Enter the category number ({min(value_range)}-{max(value_range)}): ")) - 1
        
        if category_choice in range(len(expense_categories)):
            new_expense = Expense(name = expense_name, category = expense_categories[category_choice], amount = expense_amount)
            return new_expense
        else:
            print(f"Invalid choice. Please enter a number between {min(value_range)} and {max(value_range)}.")

def save_expense_to_file(expense: Expense, expense_file_path):
    print(f"Saving user expense: {expense} to {expense_file_path}")
    with open(expense_file_path, "a", encoding="utf-8") as file:
        file.write(f"{expense.name},{expense.amount},{expense.category}\n")

def summarize_expenses(expense_file_path, budget):
    expenses: list[Expense] = []
    with open(expense_file_path, "r", encoding="utf-8") as file:
        lines = file.readlines()
        for line in lines:
            stripped_line = line.strip()
            expense_name, expense_amount, expense_category = stripped_line.split(",")
            line_expense = Expense(name=expense_name, amount=float(expense_amount), category=expense_category)
            expenses.append(line_expense)
    
    amount_by_category = {}
    for expense in expenses:
        key = expense.category
        if key in amount_by_category:
            amount_by_category[key] += expense.amount
        else:
            amount_by_category[key] = expense.amount
    
    print("📊 Expense Summary by Category:")
    for key, total in amount_by_category.items():
        print(f"  {key}: ₹{total:.2f}")
    
    total_expenses = sum([x.amount for x in expenses])
    print(f"Total Expenses: ₹{total_expenses:.2f}")

    remaining_budget = budget - total_expenses
    print(f"Remaining Budget: ₹{remaining_budget:.2f}")

    now = datetime.datetime.now()
    days_in_month = calendar.monthrange(now.year, now.month)[1]
    remaining_days = days_in_month - now.day
    daily_budget = remaining_budget / remaining_days if remaining_days > 0 else 0
    print(green(f"Daily Budget for the rest of the month: ₹{daily_budget:.2f}"))

def green(text):
    return f"\033[92m{text}\033[0m"

if __name__ == "__main__":
    main()