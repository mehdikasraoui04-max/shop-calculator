price = float(input("Price: "))
quantity = int(input("Quantity: "))
total = price * quantity

if total >= 500:
    total = total * 0.9
    print("You get 10% discount!")
    print("You win a gift card!")

print("Total:", total, "DH")