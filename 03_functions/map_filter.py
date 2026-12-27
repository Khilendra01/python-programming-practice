#Chaining filter() and map() together
numbers = [1, 2, 3, 4, 5, 6, 7, 8]
# Step 1: Keep numbers > 4  -> [5, 6, 7, 8]
# Step 2: Double them       -> [10, 12, 14, 16]
large_doubled = list(map(lambda x: x * 2, filter(lambda x: x > 4, numbers)))
print("Filtered & Doubled:", large_doubled)
