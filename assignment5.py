print("=== Food Truck Order System ===")
print("Enter food type: appetizer, entree, or dessert")
print("Type 'done' when finished ordering\n")
total = 0.0
while True:
    food_type = input("Enter food type: ")
    if food_type == 'done':
        break
    elif food_type == "appetizer":
     total +=5
     print("Price: $5.00")
    elif food_type == "entree":
     total += 11
     print("Price: $11.00")
    elif food_type == "dessert":
     total += 6.50
     print("Price: $6.50")
    else:
      print("Invalid food type. Please enter appetizer, entree, or dessert. ")

    print(f"Current total: ${total:.2f}\n")

print("\n=== Order Summary ===")
print(f"Subtotal: ${total:.2f}")
if total >= 35.00:
  total -= 4.50
  print("Combo Deal Discount: -$4.50")

print(f"Final Total: ${total:.2f}")
print("Thank you for your order!")
