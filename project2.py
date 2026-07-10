print("===================================")
print("        EXPENSE TRACKER")
print("===================================")
print("Enter your expenses one by one.")
print("Type 'quit' to stop entering expenses.\n")

# Variable to store total expense
total = 0

# Loop to accept multiple expenses
while True:

    expense = input("Enter Expense: ")

    # Stop the program
    if expense.lower() == "quit":
        break

    try:
        # Convert input into integer
        expense = int(expense)

        # Add expense to total
        total = total + expense

        print("Expense Added Successfully!")
        print("Current Total Spent:", total)
        print()

    except ValueError:
        print("Invalid Input! Please enter a valid number.\n")

# Display final total
print("===================================")
print("Total Spent:", total)
print("===================================")
print("Thank You!")