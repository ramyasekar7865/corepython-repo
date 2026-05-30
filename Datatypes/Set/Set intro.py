#SET
my_set={1,2,2,3,4,3,5,6,7}
print(my_set)
#1.ADD--- adds single value
my_set.add(10)
print(my_set)
#2.Update--- adds multiple value
my_set.update([11,12,13])
print(my_set)
#3.REMOVE-- if not error show 
my_set.remove(11)
print(my_set)
#
#my_set.remove(20)
#print(my_set)
#4.DISCARD-- if not no error
my_set.discard(10)
print(my_set)
#
my_set.discard(20)
print(my_set)
#5.pop()- remove random
my_set.pop()
print(my_set)
#6.CLEAR()
my_set.clear()
print(my_set)



