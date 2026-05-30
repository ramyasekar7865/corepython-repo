def add(a,b):
    return a+b
def subtract(a,b):
    return a-b
def multiply(a,b):
    return a*b
def divide(a,b):
    if b!=0:
        return a/b
    else:
        print("Error:Division by Zero!")
print("Simple calculator")
print("------------")
while True:
    print("Operations:")
    print("1.Addition:")
    print("2.Subtraction:")
    print("3.Multiplication:")
    print("4.Division:")
    print("5.Exit:")
    choice=input("Enter your choice(1-5):")
    if choice=="5":
        print("Calculator program has been ended.")
        break
    num1=float(input("Enter the first number:"))
    num2=float(input("Enter the second number:"))
    if choice=="1":
        result=add(num1,num2)
        print("Result:",result)
    elif choice=="2":
        result=subtract(num1,num2)
        print("Result:",result)
    elif choice=="3":
        result=multiply(num1,num2)
        print("Result:",result)
    elif choice=="4":
        result=divide(num1,num2)
        print("Result:",result)
        if result is not None:
            print("Result:",result)
        else:
            print("Invalid choice.Please enter a number between 1 and 5.")
        
        
    