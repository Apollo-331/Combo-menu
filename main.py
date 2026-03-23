print("Welcome to Sandwich Shop!")

# --- sandwich selection ---
print("\nWhat kind of sandwich would you like?")
print("1. Chicken - $5.25")
print("2. Beef - $6.25")
print("3. Tofu - $5.75")

sandwiches = {
    "1": ("Chicken", 5.25),
    "2": ("Beef", 6.25),
    "3": ("Tofu", 5.75)
}

total_cost = 0.0
choice = input("\nEnter your choice (1-3): ")
if choice in sandwiches:
    name, price = sandwiches[choice]
    print(f"\nYou selected: {name} - ${price:.2f}")
    total_cost += price
else:
    print("\nInvalid choice. Please select 1, 2, or 3.")

# --- drink selection ---
print("\nWhat kind of drink would you like?")
print("1. small - $1.00")
print("2. medium - $1.75")
print("3. large - $2.25")
print("4. no drink")

Drinks = {
    "1": ("small", 1.00),
    "2": ("medium", 1.75),
    "3": ("large", 2.25),
    "4": ("none", 0.00)
}

choice = input("\nEnter your choice (1-4): ")
if choice in Drinks:
    name, drink_price = Drinks[choice]
    print(f"\nYou selected: {name} - ${drink_price:.2f}")
    total_cost += drink_price
else:
    print("\nInvalid choice. Please select 1, 2, 3, or 4.")

# --- fries selection ---
print("\nWould you like fries?")
print("1. Yes")
print("2. No")

choice = input("\nEnter your choice (1-2): ")
if choice == "1":
    print("\nWhat size fries would you like?")
    print("1. small - $1.00")
    print("2. medium - $1.50")
    print("3. large - $2.00")
    fries_sizes = {
        "1": ("small", 1.00),
        "2": ("medium", 1.50),
        "3": ("large", 2.00)
    }
    size_choice = input("\nEnter your choice (1-3): ")
    if size_choice in fries_sizes:
        size_name, fries_price = fries_sizes[size_choice]
        print(f"\nYou selected {size_name} fries - ${fries_price:.2f}")
        total_cost += fries_price
    else:
        print("\nInvalid choice for fries size.")
elif choice == "2":
    print("\nNo fries selected.")
else:
    print("\nInvalid choice. Please select 1 or 2.")

#--- total cost so far ---
print(f"\nYour total cost is ${total_cost:.2f}")

#--- katchup packets ---
print("\nWould you like ketchup packets?")
print("1. Yes")
print("2. No")
choice = input("\nEnter your choice (1-2): ")
if choice == "1":
    print("\nhow many ketchup packets would you like?")
    ketchup_count = int(input("\nEnter the number of ketchup packets: "))
    ketchup_price = ketchup_count * 0.25
    print(f"\nYou selected {ketchup_count} ketchup packets - ${ketchup_price:.2f}")
    total_cost += ketchup_price
elif choice == "2":
    print("\nNo ketchup packets selected.")
else:
    print("\nInvalid choice. Please select 1 or 2.")
