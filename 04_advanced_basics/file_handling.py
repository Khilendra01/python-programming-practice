# filehandling.py - Reading and Writing Files (Without 'with')

filename = "notes.txt"

# 1. Writing to a file ("w" creates a new file or overwrites an existing one)
file = open(filename, "w")
file.write("Line 1: Learning Python file handling.\n")
file.write("Line 2: Manually closing files with .close().\n")
file.close()  # Must close to save changes and free resources


# 2. Appending to a file ("a" adds new text to the end without erasing)
file = open(filename, "a")
file.write("Line 3: Appended a new line!\n")
file.close()


# 3. Reading the entire file at once ("r" is the default mode)
file = open(filename, "r")
content = file.read()
file.close()

print("--- Full Content ---")
print(content)


# 4. Reading line by line
print("--- Line by Line ---")
file = open(filename, "r")
for line in file:
    print(line.strip())
file.close()
