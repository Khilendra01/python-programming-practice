# sets.py

# 1. Create a set (unordered, unindexed, and automatically removes duplicates)
fruits = {"apple", "banana", "cherry", "apple"}
print("Fruits set:", fruits)

# 2. Add and remove items
fruits.add("mango")
fruits.remove("banana")
print("Updated set:", fruits)

# 3. Set operations (Union, Intersection, Difference)
set_a = {1, 2, 3, 4}
set_b = {3, 4, 5, 6}

print("Union (all unique items):", set_a | set_b)
print("Intersection (common items):", set_a & set_b)
print("Difference (in A, not in B):", set_a - set_b)
