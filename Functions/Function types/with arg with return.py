def search_number(num_list,n):
    if n in num_list:
        return f"{n} exists in the list."
    else:
        return f"{n} does not exist in the list."

num_list = []
while True:
     num = int(input("Enter an integer: "))
     num_list.append(num)
     if num==10:
         break
n=int (input("Enter a number"))
m=search_number(num_list,n)
print(m)                                         