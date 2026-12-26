# tuples.py

fruits = ("apple", "banana", "cherry")
more_fruits = ("mango", "orange")

# 1. Combine (Concatenate) tuples
all_fruits = fruits + more_fruits
print("Combined:", all_fruits)

# 2. Repeat a tuple
double_fruits = fruits * 2
print("Repeated:", double_fruits)

# 3. Check if an item exists
print("Is apple in fruits?", "apple" in fruits)

# 4. Find the length
print("Total items:", len(all_fruits))

# 5. Count and find index
print("Count of apple:", double_fruits.count("apple"))
print("Index of cherry:", fruits.index("cherry"))
