# comprehensions.py - List, Dictionary & Set Comprehensions

numbers = [1, 2, 3, 4, 5, 6]

# 1. Basic List Comprehension (replaces map)
# Syntax: [expression for item in iterable]
squares = [n ** 2 for n in numbers]
print("Squares:", squares)  # [1, 4, 9, 16, 25, 36]


# 2. Filtering with 'if' (replaces filter)
# Syntax: [expression for item in iterable if condition]
evens = [n for n in numbers if n % 2 == 0]
print("Evens:", evens)      # [2, 4, 6]


# 3. Transforming + Filtering together (replaces map + filter)
large_doubled = [n * 2 for n in numbers if n > 3]
print("Large doubled:", large_doubled)  # [8, 10, 12]


# 4. Conditional expression (if/else inside the output)
labels = ["Even" if n % 2 == 0 else "Odd" for n in range(1, 5)]
print("Labels:", labels)    # ['Odd', 'Even', 'Odd', 'Even']


# 5. Dictionary Comprehension
# Syntax: {key: value for item in iterable}
square_map = {n: n ** 2 for n in range(1, 5)}
print("Square dict:", square_map)  # {1: 1, 2: 4, 3: 9, 4: 16}


# 6. Set Comprehension (automatically removes duplicates)
words = ["apple", "ant", "banana", "bat"]
first_letters = {w[0] for w in words}
print("Unique first letters:", first_letters)  # {'a', 'b'}
