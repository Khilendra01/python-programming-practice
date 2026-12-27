#filter() - Keeps only items where the function returns True
evens = list(filter(lambda x: x % 2 == 0, numbers))
print("Evens:", evens)      # [2, 4, 6, 8]
