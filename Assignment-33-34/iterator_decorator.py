
import time
from functools import wraps


# Task 1: Fibonacci Iterator

class Fibonacci:
    def __init__(self, limit):
        self.limit = limit
        self.a = 0
        self.b = 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.a >= self.limit:
            raise StopIteration

        current = self.a
        self.a, self.b = self.b, self.a + self.b

        return current


print("Fibonacci Numbers:")

for number in Fibonacci(50):
    print(number)


# Task 2: Timer Decorator

def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.time()

        result = func(*args, **kwargs)

        end_time = time.time()

        print("Execution Time:", end_time - start_time, "seconds")

        return result

    return wrapper


@timer
def add_numbers():
    return sum(range(1000000))


result = add_numbers()

print("Sum:", result)
print("Function Name:", add_numbers.__name__)
