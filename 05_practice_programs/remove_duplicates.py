numbers = [1, 2, 2, 3, 4, 4, 5]
#using set
result1 = list(set(numbers))
print(result1)

#using keys of dict
result2 = list(dict.fromkeys(numbers))
print(result2)
