# dictionaries.py

# 1. Create a dictionary (key: value pairs)
student = {
    "name": "Aarav",
    "age": 20,
    "course": "Python"
}
print("Student:", student)

# 2. Access values
print("Name:", student["name"])
print("Grade (safe lookup):", student.get("grade", "Not assigned"))

# 3. Add and update items
student["grade"] = "A"      # Adds a new key-value pair
student["age"] = 21         # Updates an existing value
print("Updated:", student)

# 4. Remove an item
student.pop("course")

# 5. Loop through keys and values
for key, value in student.items():
    print(f"{key}: {value}")
