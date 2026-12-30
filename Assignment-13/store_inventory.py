
prices = {
    "apple": 50,
    "banana": 30,
    "milk": 60,
    "bread": 40,
    "eggs": 80
}

out_of_stock = {"milk", "eggs"}

orders = [
    ["apple", "banana"],
    ["milk", "bread"],
    ["apple", "eggs"],
    ["banana", "bread"]
]

total = 0

for order in orders:
    print("\nNew Order:")

    for item in order:
        if item in out_of_stock:
            print(item, "is unavailable")
        else:
            print(item, "Price:", prices[item])
            total += prices[item]

print("\nFinal Order Value:", total)
