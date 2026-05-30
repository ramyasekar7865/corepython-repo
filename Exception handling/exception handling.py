try:
    a=int(input("Enter a number:"))
    b=int(input("Enter another number:"))
    result=a/b
except valueError:
    print("Error:Invalid input, please enter numbers only.")
except ZeroDivisionError:
    print("Error: Cannot divide by zero.")
else:
    print("Result:",result)
finally:
    print("This block always executes.")