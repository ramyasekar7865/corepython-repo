import time

def cal_sqre(num):
    print("Calculate the Square of the given number")
    for n in num:
        time.sleep(2)
        print('Square is:',n*n)
def cal_cube(num):
    print("Calculate the Cube of the given number")
    for n in num:
        time.sleep(3)
        print('Cube is:',n*n*n)
list1=[4,5,6,7,2]
t1=time.time()
cal_sqre(list1)
cal_cube(list1)
# time.time= current time 
print("Total time taken by threads is:",time.time()  - t1)