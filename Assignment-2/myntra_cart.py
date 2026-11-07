item1 = float(input("Enter first item price: "))
item2 = float(input("Enter second item price: "))

subtotal = item1 + item2
discount = subtotal * 15 / 100
delivery_fee = 99
total = subtotal - discount + delivery_fee

print("First Item:", item1)
print("Second Item:", item2)
print("Subtotal:", subtotal)
print("Promo Discount (15%):", discount)
print("Delivery Fee:", delivery_fee)
print("Final Total:", total)