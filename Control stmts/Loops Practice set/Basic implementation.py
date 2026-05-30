a1=int(input("Enter the first number of a1:"))
a2=int(input("Enter the second number of a2:"))
b1=int(input("Enter the first number of b1:"))
b2=int(input("Enter the second number of b2:"))
a=a1+a2
b=b1+b2
print("Sum of a1 and a2=",a)
print("Sum of b1 and b2=",b)
print("before swapping:")
print("a=",a)
print("b=",b)
a,b=b,a
print("After swapping")
print("a=",a)
print("b=",b)
