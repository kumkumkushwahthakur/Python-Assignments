total_bill = float(input("Enter total bill amount: "))
friends = int(input("Enter number of friends: "))

tip = total_bill * 10 / 100
final_bill = total_bill + tip
per_person = final_bill / friends

print("Original Bill:", total_bill)
print("Tip (10%):", tip)
print("Final Bill:", final_bill)
print("Friends: ", friends)
print("Each Person Pays:", per_person)