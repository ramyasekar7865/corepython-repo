import random

#1.Random integer between 1 and 10\
rand_int=random.randint(800,1000)
print("Random integer:",rand_int)

#2.Random choice from a list
fruits=["apple","banana","cherry","orange"]
rand_fruit=random.choice(fruits)
print("Random fruit:",rand_fruit)

#3.Shuffle a list
numbers=[1,2,3,10,5]
random.shuffle(numbers)
print("Shuffled list:",numbers) 