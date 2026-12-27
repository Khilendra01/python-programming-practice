a = int(input("Enter a number : "))
if(a>0):
    print("Positive number")
elif(a<0):
    print("Negative number")
else:
    print("Zero")

#Comprehension method
print("Positive" if a>0 else "Negative" if a<0 else "Zero")
