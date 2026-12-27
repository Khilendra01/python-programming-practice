# exceptions.py - Error Handling in Python

# 1. Basic try / except (catching division by zero)
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Error: Cannot divide by zero!")

# 2. Catching multiple specific errors + reading the error message
try:
    num = int("abc")  # Fails with ValueError
    print(100 / num)
except ValueError as e:
    print(f"Invalid number entered: {e}")
except ZeroDivisionError:
    print("Cannot divide by zero!")

# 3. Using 'else' and 'finally' (great with manual file handling)
file = None
try:
    file = open("missing_file.txt", "r")
except FileNotFoundError:
    print("File not found! Check the filename.")
else:
    # Runs ONLY if no error happened in 'try'
    print(file.read())
finally:
    # ALWAYS runs, whether an error happened or not
    if file:
        file.close()
    print("Cleanup complete.")

# 4. Raising your own error with 'raise'
def set_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative!")
    print(f"Age set to {age}")

try:
    set_age(-5)
except ValueError as err:
    print("Caught custom error:", err)
