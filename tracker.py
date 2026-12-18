# Expense Tracker - Installment 6: Every Job a Function
# Author: Zeus Zyrix Z. Tablada


def print_banner():
    """Print the program banner."""
    print("=" * 40)
    print("\t\tEXPENSE TRACKER")
    print("\tKnow where your money goes.")
    print("=" * 40)


def print_menu():
    """Print the main menu."""
    print("\nMAIN MENU")
    print("\t[1] Add an expense")
    print("\t[2] View all expenses (Coming soon)")
    print("\t[3] Show total spent")
    print("\t[4] Exit")


def print_footer(name):
    """Say goodbye to the user and print the footer."""
    print(f"Goodbye, {name}!")
    print("-" * 40)
    print("Made by: Zeus Zyrix Z. Tablada | Installment 6")
    print("=" * 40)


def calculate_tax(subtotal, tax_percent):
    """Return the tax on a subtotal."""
    return subtotal * tax_percent / 100


def size_message(amount):
    """Return the size message for an expense amount."""
    if amount > 200:
        return "Huge expense - are you sure?"
    elif amount > 100:
        return "Big expense."
    elif amount > 50:
        return "Moderate expense."
    return "Small expense."


def show_total(subtotal, count, tax_percent, budget):
    """Print the count, totals and budget verdict."""
    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    left = budget - total
    print(f"Expenses:\t{count}")
    print(f"Subtotal:\t${subtotal:.2f}")
    print(f"Tax ({tax_percent}%):\t${tax:.2f}")
    print(f"Grand total:\t${total:.2f}")
    if total > budget:
        print(f"Over budget by ${-left:.2f}!")
    elif total > budget * 0.9:
        print(f"Careful: only ${left:.2f} left.")
    else:
        print(f"Within budget. ${left:.2f} left.")


def main():
    """Run the whole tracker."""
    print_banner()
    name = input("What's your name? ")
    tax_percent = float(input("Tax rate %? "))
    budget = float(input("Your budget? "))
    print(f"Welcome, {name}!")

    subtotal = 0
    count = 0
    choice = ""
    while choice != "4":
        print_menu()
        choice = input("Choose 1-4: ")
        if choice == "1":
            amount = float(input("Amount? "))
            subtotal += amount
            count += 1
            print(f"  {size_message(amount)}")
        elif choice == "2":
            print("Coming soon: the tracker can't remember each item yet.")
        elif choice == "3":
            show_total(subtotal, count, tax_percent, budget)
        elif choice == "4":
            print_footer(name)
        else:
            print("Invalid choice. Please choose 1, 2, 3, or 4.")


main()