print("Welcome to Sandwich Shop!")
print("\nWhat kind of sandwich would you like?")
print("1. Chicken - $5.25")
print("2. Beef - $6.25")
print("3. Tofu - $5.75")


sandwiches = {
    "1": ("Chicken", 5.25),
    "2": ("Beef", 6.25),
    "3": ("Tofu", 5.75)
}

choice = input("\nEnter your choice (1-3): ")
if choice in sandwiches:
    name, price = sandwiches[choice]
    print(f"\nYou selected: {name} - ${price:.2f}")
else:
    print("\nInvalid choice. Please select 1, 2, or 3.")

