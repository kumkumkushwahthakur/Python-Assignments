pocket_money = float(input("Enter monthly pocket money: "))

canteen = float(input("Enter canteen expenses: "))
transport = float(input("Enter transport expenses: "))
shopping = float(input("Enter shopping expenses: "))

total_expenses = canteen + transport + shopping
savings = pocket_money - total_expenses
is_budget_safe = savings >= 0

print("Pocket Money:", pocket_money)
print("Canteen Expenses:", canteen)
print("Transport Expenses:", transport)
print("Shopping Expenses:", shopping)
print("Total Expenses:", total_expenses)
print("Remaining Savings:", savings)
print("Is Budget Safe:", is_budget_safe)
