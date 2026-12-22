price = float(input("Enter the price of the item: "))
print(f"Item Price: ${price:.2f}")

quantity = int(input("Enter the quantity of the item: "))
subtotal = price * quantity
discount = float(input("Enter the discount percentage: "))

if discount >= 50:
    tier = "Heavy Clearance"
elif 30 <= discount < 50:
    tier = "Low Clearance"
elif 10 <= discount < 30:
    tier = "Standard Clearance"
else:
    tier = "No Discount"

if tier != "No Discount":
    total_cost = subtotal * (1 - discount / 100)
    print(f"Discount applied: {discount:g}% ({tier})")
else:
    discount = 0
    total_cost = subtotal
    print(f"Discount applied: none ({tier})")

print(f"Total Cost: ${total_cost:.2f}")
print(
    f"You purchased {quantity} item(s) at ${price:.2f} each "
    f"with a {discount:g}% discount, for a total cost of ${total_cost:.2f}."
)
cart = []

while True:
    enter = input("Enter the price of the item (or type 'exit' to quit): ").strip()
    if enter.lower() == "exit":
        print("Exiting the program.")
        break

    try:
        price = float(enter)
        quantity = int(input("Enter the quantity of the item: "))
        discount = float(input("Enter the discount percentage: "))
    except ValueError:
        print("Invalid input. Please enter numeric values.")
        continue

    subtotal = price * quantity

    if discount >= 50:
        tier = "Heavy Clearance"
    elif 30 <= discount < 50:
        tier = "Low Clearance"
    elif 10 <= discount < 30:
        tier = "Standard Clearance"
    else:
        tier = "No Discount"

    if tier != "No Discount":
        total_cost = subtotal * (1 - discount / 100)
        applied_discount = discount
        print(f"Discount applied: {applied_discount:g}% ({tier})")
    else:
        applied_discount = 0
        total_cost = subtotal
        print(f"Discount applied: none ({tier})")

    cart.append(total_cost)
    print(
        f"Line total: ${total_cost:.2f} "
        f"({quantity} x ${price:.2f} @ {applied_discount:g}% off)"
    )

print("\n--- Receipt ---")
for i, item_total in enumerate(cart, start=1):
    print(f"Item {i}: ${item_total:.2f}")

print(f"Items bought: {len(cart)} | Cart Total: ${sum(cart):.2f}")
