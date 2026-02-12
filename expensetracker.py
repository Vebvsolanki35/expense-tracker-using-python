expenses = []   # this will store all expenses

print("WELCOME TO EXPENSE TRACKER")

while True:

    print("\n1. Add Expense")
    print("2. Show All Expenses")
    print("3. Show Total Spending")
    print("4. Exit")

    choice = input("Enter your choice: ")

    # Add Expense
    if choice == "1":
        date = input("Enter date: ")
        category = input("Enter category: ")
        description = input("Enter description: ")
        amount = int(input("Enter amount: "))

        expense = {
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        }

        expenses.append(expense)
        print("Expense added successfully!")

    # Show All Expenses
    elif choice == "2":
        if len(expenses) == 0:
            print("No expenses added yet.")
        else:
            print("\nYour Expenses:")
            for e in expenses:
                print("Date:", e["date"])
                print("Category:", e["category"])
                print("Description:", e["description"])
                print("Amount:", e["amount"])
                print("-------------------")

    # Show Total Spending
    elif choice == "3":
        total = 0
        for e in expenses:
            total = total + e["amount"]

        print("Total Spending:", total)

    # Exit
    elif choice == "4":
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice. Try again.")