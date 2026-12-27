a = int(input("Enter a number : "))
if(a%2 == 0):
    print("Even number")
else:
    print("Odd number")

#comprehension method
print("Even" if a%2==0 else "Odd")
