def prime(num):
    if num<=1:# 0,1, negative values -- not a prime number
        print(num,"is not prime")
        return
    for i in range(2,num):#range(2,13)
        if num%i==0:# i values=2,3,4,5,6,7,8,9,10,11,12 #% modulas- remainder 0 -- not prime #13/2 ,13/3, 13/4
            print(num,"is not prime")
            return
    print(num,"is prime")
prime(13)