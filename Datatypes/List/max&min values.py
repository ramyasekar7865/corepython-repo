num_list=[]
n=int(input("Enter the number of elements:"))
for i in range(n):
    num=int(input("Enter an integer:"))
    num_list.append(num)
max_value=max(num_list)
min_value=min(num_list)
print("Maximum value:",max_value)
print("Minimum value:",min_value)