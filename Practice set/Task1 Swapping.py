#Swapping
#3 bottle 1 milk 1 water 1 empty
a=int(input("Enter the first number:"))
b=int(input("Enter the second number:"))
#c empty
c=a
#a empty
a=b
#now b empty
b=c
print("a:",a)
print("b:",b)
#without c
# print("b:",a+b-a)
x=10
y=20
#x&y add x store
x=x+y
#x=10+20=30
#new x &y subtract y store
y=x-y
#y=30-20=10

x=x-y
#x=30-10=20
print(x,y)
