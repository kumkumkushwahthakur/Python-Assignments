#1. Nested Loops: Prime Numbers
for num in range(2, 51):
    count = 0

    for i in range(1, num + 1):
        if num % i == 0:
            count = count + 1

    if count == 2:
        print(num)

#2. Fibonacci Sequence

a = 0
b = 1
num = 0
while num < 10:
    print(a)

    a, b = b, a + b

    num = num + 1
