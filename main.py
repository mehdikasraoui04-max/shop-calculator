total = 0
receipt = []

while True:
    name = input("Product (or press Enter to finish): ")
    if name == "":
        break
    price = float(input("Price: "))
    quantity = int(input("Quantity: "))
    line = price * quantity
    total = total + line
    receipt.append(f"{name}  x{quantity}  = {line} DH")

print("----- RECEIPT -----")
for item in receipt:
    print(item)

if total >= 500:
    total = total * 0.9
    print("10% discount")

print("TOTAL:", total, "DH")