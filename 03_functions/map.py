numbers = [1, 2, 3, 4, 5, 6, 7, 8]

# 1. map() - Applies a function to every item
squares = list(map(lambda x: x ** 2, numbers))
print("Squares:", squares)  # [1, 4, 9, 16, 25, 36, 49, 64]

# 2. Using regular functions instead of lambda (cleaner for complex logic)
def to_celsius(fahrenheit):
    return round((fahrenheit - 32) * 5 / 9, 1)

temps_f = [32, 68, 77, 104]
temps_c = list(map(to_celsius, temps_f))
print("Celsius:", temps_c)  # [0.0, 20.0, 25.0, 40.0]
