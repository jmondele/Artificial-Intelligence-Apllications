from functions import get_items_and_costs, get_tax_rate, print_receipt

def main():
    print("Developer: Jose Mon, IT")
    print("Simple Shopping Cart!\n")

    print("Program Requirements:")
    print("1. Capture user-entered shopping items.")
    print("2. Retrieve cost for each item.")
    print("3. Print items, cost, and total of all items.")
    print("4. Must perform data and range validation.\n")

    print("***Extra credit (10 pts):***")
    print("  a. Request tax rate: between 1% and 10%.")
    print("  b. Print pre-tax total, total tax, and total amount with tax.")
    print("  c. Must perform data and range validation.\n")

    items = get_items_and_costs()
    tax_rate = get_tax_rate()
    print_receipt(items, tax_rate)

if __name__ == "__main__":
    main()
