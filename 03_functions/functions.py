# functions.py - Basic Python Functions

# 1. Basic function (no inputs, no return)
def say_hello():
    print("Hello! Welcome to functions.")

say_hello()


# 2. Function with parameters (inputs)
def greet_user(name):
    print(f"Hi {name}, nice to meet you!")

greet_user("Khilendra")


# 3. Function with a return value (output)
def add_numbers(a, b):
    return a + b

total = add_numbers(5, 3)
print("Sum:", total)


# 4. Default parameter values
def power(base, exponent=2):
    return base ** exponent

print("Square of 4:", power(4))       # Uses default exponent=2 -> 16
print("Cube of 4:", power(4, 3))      # Overrides default -> 64


# 5. Returning multiple values (returns a tuple)
def get_min_max(numbers):
    return min(numbers), max(numbers)

low, high = get_min_max([10, 4, 25, 8])
print(f"Lowest: {low}, Highest: {high}")
