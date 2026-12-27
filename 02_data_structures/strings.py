# strings.py - Basic Python String Operations

# 1. Creating strings
name = "Khilendra"
greeting = 'Hello, World!'
bio = """Learning Python
one script at a time."""

# 2. Concatenation & f-strings
welcome = greeting + " My name is " + name + "."
formatted_msg = f"Hi {name}, welcome to Python!"
print(formatted_msg)

# 3. Length, Indexing & Slicing
word = "Python"
print("Length:", len(word))           # 6
print("First letter:", word[0])       # P
print("Last letter:", word[-1])       # n
print("Sliced (0 to 3):", word[0:3])  # Pyt
print("Reversed:", word[::-1])        # nohtyP

# 4. Common String Methods
messy_text = "   python programming   "
cleaned = messy_text.strip()          # Removes extra spaces
print("Uppercase:", cleaned.upper())
print("Title Case:", cleaned.title())
print("Replaced:", cleaned.replace("python", "modern"))

# 5. Splitting, Joining & Checking
words = cleaned.split(" ")            # ['python', 'programming']
joined = "-".join(words)              # 'python-programming'
print("Joined:", joined)
print("Contains 'pro':", "pro" in cleaned)  # True
