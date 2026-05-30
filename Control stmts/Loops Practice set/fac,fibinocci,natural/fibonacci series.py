n=int(input("Enter a number:"))
t0=0
t1=1
nt=t0+t1
print("Fibonacci series:",t0,t1,end=",")
for i in range(3, n+1):
    print(nt,end=",")
    t0=t1
    t1=nt
    nt=t0+t1
    