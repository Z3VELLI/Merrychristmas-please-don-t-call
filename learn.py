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
