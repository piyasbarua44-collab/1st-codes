"""A simple command-line expense tracker in Python: add expenses, list them and see the total."""

def main():
    expense = []  # Kept outside the loop so data is not reset
    while True:
        print("1. Add expense\n2. Show all\n3. Show total\n4. Quit")
        choice = input("Choice: ")
        if choice == "1":
            add_expense(expense)
        elif choice == "2":
            show_expense(expense)
        elif choice == "3":
            show_total(expense)
        elif choice == "4":
            print("Bye!")
            break
        else:
            print("Invalid Choice")


def add_expense(expense):
    # Ask for an item and amount, then save them.
    item = get_item()
    amount = get_amount()
    # Each expense is stored as a dictionary
    expense.append({"item": item, "amount": amount})


def get_item():
    # Keep asking until the item name is not empty.
    while True:
        item = input("Item: ").strip()
        if item == "":
            print("Enter an item")
        else:
            return item


def get_amount():
    # Keep asking until the amount is a positive whole number.
    while True:
        try:
            amount = int(input("Amount: "))
            if amount > 0:
                return amount
            print("Enter a positive number")
        except ValueError:  # Input was not a whole number
            print("Enter a number")


def show_expense(expense):
    # Print all saved expenses.
    if len(expense) == 0:
        print("No expenses yet")
    for i in expense:
        print(i["item"], "-", i["amount"])


def show_total(expense):
    # Print the sum of all amounts.
    total = 0
    for e in expense:
        total += e["amount"]
    print("Total:", total)


main()
