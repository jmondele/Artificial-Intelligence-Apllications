def get_item_name(i):
    while True:
        name = input(f"Enter item{i} name: ").strip()
        if name == "-1":
            return None
        if name:
            return name
        else:
            print("No item name entered! Try again.")

def get_item_cost(name):
    while True:
        try:
            cost = float(input(f"Enter {name} cost: $"))
            if 1 <= cost <= 100:
                return cost
            else:
                print("Item cost must be between $1 and $100.")
        except ValueError:
            print("Not a float! Try again.")

def get_items_and_costs():
    items = {}
    i = 1
    while True:
        name = get_item_name(i)
        if name is None:
            print("Stopping list!")
            break
        cost = get_item_cost(name)
        items[name] = cost
        i += 1
    return items

def get_tax_rate():
    while True:
        try:
            rate = float(input("Enter tax rate (%): "))
            if 1 <= rate <= 10:
                return rate / 100
            else:
                print("Tax rate must be between 1% and 10%.")
        except ValueError:
            print("Not a float! Try again.")

def print_receipt(items, tax_rate):
    print("\nItem\tCost")
    for name, cost in items.items():
        print(f"{name}\t{cost:.2f}")

    total = sum(items.values())
    tax = total * tax_rate
    grand_total = total + tax

    print(f"\nPre-tax Total: ${total:.2f}")
    print(f"Tax ({tax_rate * 100:.1f}%): ${tax:.2f}")
    print(f"Total with Tax: ${grand_total:.2f}")


