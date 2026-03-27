print("Welcome to Sandwich Shop! what would you like to order?")

sandwiches = {
    "1": ("Chicken", 5.25),
    "2": ("Beef", 6.25),
    "3": ("Tofu", 5.75)
}

drinks = {
    "1": ("small", 1.00),
    "2": ("medium", 1.75),
    "3": ("large", 2.25),
    "4": ("no drink", 0.00)
}

fries_sizes = {
    "1": ("small", 1.00),
    "2": ("medium", 1.50),
    "3": ("large", 2.00)
}

total_cost = 0.0
order_number = 0
all_orders = []

while True:
    order_number += 1
    print(f"\nStarting order #{order_number}")
    order_items = []
    order_total = 0.0

    # sandwich
    print("\nWhat kind of sandwich would you like?")
    print("1. Chicken - $5.25")
    print("2. Beef - $6.25")
    print("3. Tofu - $5.75")
    while True:
        sandwich_choice = input("Enter your choice (1-3): ")
        if sandwich_choice in sandwiches:
            sandwich_name, sandwich_price = sandwiches[sandwich_choice]
            print(f"You selected: {sandwich_name} - ${sandwich_price:.2f}")
            order_total += sandwich_price
            order_items.append(f"Sandwich: {sandwich_name} (${sandwich_price:.2f})")
            break
        else:
            print("Invalid sandwich choice. Please try again.")

    # drink
    print("\nWhat kind of drink would you like?")
    print("1. small - $1.00")
    print("2. medium - $1.75")
    print("3. large - $2.25")
    print("4. no drink")
    while True:
        drink_choice = input("Enter your choice (1-4): ")
        if drink_choice in drinks:
            drink_name, drink_price = drinks[drink_choice]
            print(f"You selected: {drink_name} - ${drink_price:.2f}")
            order_total += drink_price
            order_items.append(f"Drink: {drink_name} (${drink_price:.2f})")
            break
        else:
            print("Invalid drink choice. Please try again.")

    # fries
    print("\nWould you like fries?")
    print("1. Yes")
    print("2. No")
    fries_choice = input("Enter your choice (1-2): ")
    if fries_choice == "1":
        print("What size fries would you like?")
        print("1. small - $1.00")
        print("2. medium - $1.50")
        print("3. large - $2.00")
        fries_size_choice = input("Enter your choice (1-3): ")
        if fries_size_choice in fries_sizes:
            fries_name, fries_price = fries_sizes[fries_size_choice]
            print(f"You selected {fries_name} fries - ${fries_price:.2f}")
            order_total += fries_price
            order_items.append(f"Fries: {fries_name} (${fries_price:.2f})")
        else:
            print("Invalid fries size. no fries selected.")
    elif fries_choice == "2":
        print("No fries selected.")
        order_items.append("Fries: none")
    else:
        print("Invalid fries choice. no fries selected")

    # ketchup packets
    print("\nWould you like ketchup packets?")
    print("1. Yes")
    print("2. No")
    ketchup_choice = input("Enter your choice (1-2): ")
    if ketchup_choice == "1":
        try:
            ketchup_count = int(input("How many ketchup packets would you like? "))
            if ketchup_count < 0:
                raise ValueError
            ketchup_price = ketchup_count * 0.25
            print(f"You selected {ketchup_count} ketchup packets - ${ketchup_price:.2f}")
            order_total += ketchup_price
            order_items.append(f"Ketchup packets: {ketchup_count} (${ketchup_price:.2f})")
        except ValueError:
            print("Invalid number for ketchup packets. No ketchup added.")
            order_items.append("Ketchup packets: invalid")
    elif ketchup_choice == "2":
        print("No ketchup packets selected.")
        order_items.append("Ketchup packets: none")
    else:
        print("Invalid choice. No ketchup added.")
        order_items.append("Ketchup packets: invalid")

    print(f"\nOrder #{order_number} subtotal: ${order_total:.2f}")
    print("Order items:")
    for item in order_items:
        print(f" - {item}")
    total_cost += order_total
    all_orders.append({
        "order_number": order_number,
        "items": order_items,
        "subtotal": order_total
    })

    more = input("\nWould you like to place another order? (y/n): ").strip().lower()
    if more not in ("y", "yes"):
        break

print("\nAll orders summary:")
for order in all_orders:
    print(f"Order #{order['order_number']} subtotal: ${order['subtotal']:.2f}")
    for item in order['items']:
        print(f"  - {item}")

print(f"\nFinal total for {order_number} order(s): ${total_cost:.2f}")
print("Thank you for coming to Sandwich Shop!")
