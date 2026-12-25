# list.py

# 1. Create a list
tasks = ["wake up", "drink tea", "code"]

# 2. Access items (starts at index 0)
print("First task:", tasks[0])     # wake up
print("Last task:", tasks[-1])     # code

# 3. Modify items
tasks[1] = "drink coffee"          # Change an item
tasks.append("sleep")              # Add to the end
tasks.remove("wake up")            # Remove by value

# 4. Loop through the list
print("\nUpdated tasks:")
for task in tasks:
    print("-", task)

# 5. Quick list info
print("\nTotal tasks:", len(tasks))
