import os
from datetime import datetime

FILE_NAME = "expenses.txt"

# ------------------------------
# Step 1: File Initialization
# ------------------------------
def init_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w") as f:
            pass  # Empty file create karo

# ------------------------------
# Step 2: Add Expense
# ------------------------------
def add_expense():
    date = input("Enter date (YYYY-MM-DD) or press Enter for today: ")
    if date.strip() == "":
        date = datetime.today().strftime('%Y-%m-%d')

    amount = input("Enter amount: ")
    category = input("Enter category (Food, Transport, etc.): ")
    description = input("Enter description: ")

    with open(FILE_NAME, "a") as f:
        f.write(f"{date},{amount},{category},{description}\n")
    
    print("✅ Expense added successfully!\n")

# ------------------------------
# Step 3: View All Expenses
# ------------------------------
def view_expenses():
    if not os.path.exists(FILE_NAME) or os.path.getsize(FILE_NAME) == 0:
        print("No expenses found!\n")
        return
    
    print("\n--- All Expenses ---")
    with open(FILE_NAME, "r") as f:
        for line in f:
            date, amount, category, description = line.strip().split(",")
            print(f"{date} | ₹{amount} | {category} | {description}")
    print()

# ------------------------------
# Step 4: Filter Expenses
# ------------------------------
def filter_expenses():
    choice = input("Filter by Date or Category? (d/c): ").lower()
    keyword = input("Enter date (YYYY-MM-DD) or category: ").lower()

    with open(FILE_NAME, "r") as f:
        found = False
        for line in f:
            date, amount, category, description = line.strip().split(",")
            if (choice == "d" and date == keyword) or (choice == "c" and category.lower() == keyword):
                print(f"{date} | ₹{amount} | {category} | {description}")
                found = True
        if not found:
            print("No matching expenses found.\n")
    print()

# ------------------------------
# Step 5: Delete Expense
# ------------------------------
def delete_expense():
    view_expenses()
    target = input("Enter the exact expense line to delete (date,amount,category,description): ")

    with open(FILE_NAME, "r") as f:
        lines = f.readlines()
    
    with open(FILE_NAME, "w") as f:
        deleted = False
        for line in lines:
            if line.strip() != target.strip():
                f.write(line)
            else:
                deleted = True

    if deleted:
        print("✅ Expense deleted!\n")
    else:
        print("Expense not found!\n")

# ------------------------------
# Step 6: Monthly Summary
# ------------------------------
def monthly_summary():
    month = input("Enter month (YYYY-MM): ")
    total = 0
    category_summary = {}

    with open(FILE_NAME, "r") as f:
        for line in f:
            date, amount, category, description = line.strip().split(",")
            if date.startswith(month):
                total += float(amount)
                category_summary[category] = category_summary.get(category, 0) + float(amount)

    print(f"\n📅 Monthly Summary for {month}")
    print(f"Total spent: ₹{total}")
    for cat, amt in category_summary.items():
        print(f"{cat}: ₹{amt}")
    print()

# ------------------------------
# Step 7: Main Menu
# ------------------------------
def main():
    init_file()
    while True:
        print("=== Personal Expense Tracker ===")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Filter Expenses")
        print("4. Delete Expense")
        print("5. Monthly Summary")
        print("6. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            filter_expenses()
        elif choice == "4":
            delete_expense()
        elif choice == "5":
            monthly_summary()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice! Try again.\n")

if __name__ == "__main__":
    main()
