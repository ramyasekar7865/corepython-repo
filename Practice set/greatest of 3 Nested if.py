num1=int(input("Enter the first Number:"))
num2=int(input("Enter the second Number:"))
num3=int(input("Enter the third Number:"))

if num1>num2:
    if num1>num3:
        print(num1,"is the greatest")
elif num2>num3 and num2>num1:
    print(num2,"is the greatest")
else:
    print(num3,"is the greatest")
 
        