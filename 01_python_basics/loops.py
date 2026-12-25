# loops.py

# 1. For loop (when you know how many times to repeat)
fruits = ["apple", "banana", "mango"]

for fruit in fruits:
    print(f"I like {fruit}")


# 2. Looping through a range of numbers
for num in range(1, 6):
    if num == 3:
        continue  # Skip 3
    if num == 5:
        break     # Stop the loop at 5
    print(num)    # Prints 1, 2, 4


# 3. While loop (repeats as long as a condition is True)
tea_cups = 3

while tea_cups > 0:
    print(f"Drinking tea... {tea_cups} left")
    tea_cups -= 1

print("All out of tea!")
