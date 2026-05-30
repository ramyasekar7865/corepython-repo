num=int(input("Enter the number:"))
if num>0:
    print("Number is Positive")
    if num%2==0:
        if num>1:
            print("The number is greater than 1")
        print("The number is even")
    else:
        print("The number is odd")
else:
    print("NUmber is Negative")
print("Thank you")