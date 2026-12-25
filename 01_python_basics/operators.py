# operators.py
# A complete overview of Python's built-in operator
    a, b = 10, 3

    # 1. Arithmetic Operators
    print("--- 1. Arithmetic Operators ---")
    print(f"{a} + {b}  = {a + b}")    # Addition: 13
    print(f"{a} - {b}  = {a - b}")    # Subtraction: 7
    print(f"{a} * {b}  = {a * b}")    # Multiplication: 30
    print(f"{a} / {b}  = {a / b:.2f}") # Division (always returns float): 3.33
    print(f"{a} // {b} = {a // b}")   # Floor Division (rounds down): 3
    print(f"{a} % {b}  = {a % b}")    # Modulus (remainder): 1
    print(f"{a} ** {b} = {a ** b}")   # Exponentiation (10^3): 1000

    # 2. Assignment Operators
    print("\n--- 2. Assignment Operators ---")
    x = 5
    x += 3   # Same as x = x + 3 -> 8
    x *= 2   # Same as x = x * 2 -> 16
    x //= 5  # Same as x = x // 5 -> 3
    print(f"Final value of x: {x}")

    # 3. Comparison Operators (Return True or False)
    print("\n--- 3. Comparison Operators ---")
    print(f"{a} == {b} : {a == b}")   # Equal to: False
    print(f"{a} != {b} : {a != b}")   # Not equal to: True
    print(f"{a} > {b}  : {a > b}")    # Greater than: True
    print(f"{a} <= {b} : {a <= b}")   # Less than or equal to: False

    # 4. Logical Operators
    print("\n--- 4. Logical Operators ---")
    is_logged_in = True
    is_admin = False
    print(f"and : {is_logged_in and is_admin}")  # True if both are True -> False
    print(f"or  : {is_logged_in or is_admin}")   # True if at least one is True -> True
    print(f"not : {not is_logged_in}")           # Reverses boolean -> False

    # 5. Identity Operators (Check if two variables point to the same object in memory)
    print("\n--- 5. Identity Operators ---")
    list1 = [1, 2, 3]
    list2 = [1, 2, 3]
    list3 = list1
    print(f"list1 is list3     : {list1 is list3}")      # True (same object)
    print(f"list1 is list2     : {list1 is list2}")      # False (different objects with same content)
    print(f"list1 == list2     : {list1 == list2}")      # True (values are equal)
    print(f"list1 is not list2 : {list1 is not list2}")  # True

    # 6. Membership Operators (Check if a value exists inside a sequence)
    print("\n--- 6. Membership Operators ---")
    colors = ["red", "green", "blue"]
    print(f"'red' in colors       : {'red' in colors}")          # True
    print(f"'yellow' not in colors: {'yellow' not in colors}")   # True

    # 7. Bitwise Operators (Operate on binary representations)
    print("\n--- 7. Bitwise Operators ---")
    m, n = 6, 3  # Binary: 6 is 110, 3 is 011
    print(f"{m} & {n}  (AND) : {m & n}")   # 010 -> 2
    print(f"{m} | {n}  (OR)  : {m | n}")   # 111 -> 7
    print(f"{m} ^ {n}  (XOR) : {m ^ n}")   # 101 -> 5
    print(f"~{m}     (NOT) : {~m}")      # Inverts bits -> -7
    print(f"{m} << 1 (Left Shift)  : {m << 1}")  # 1100 -> 12
    print(f"{m} >> 1 (Right Shift) : {m >> 1}")  # 011 -> 3
