num_list=[]
n=int(input("Enter the number of elements:"))
for i in range(n):
    num=int(input("Enter an integer:"))
    num_list.append(num)
target=int(input("Enter the number to search:"))
if target in num_list:
    print(f"{target} exists in the list.")
else:
    print(f"{target} does not exist in the list.")