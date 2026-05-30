import random
secret_number=random.randint(1,100)
print("welcome to guess the number!")
print("i'm thinking of a number between 1 and 100.")
attempts=0
while True:
    guess=int(input("take a guess: "))
    attempts+=1
    if guess==secret_number:
        print("congratulations! you guessed the number.")
        print("number of attempts:",attempts)
        break
    elif guess<secret_number:
        print("too low! try guessing a higher number")
    else:
        print("too high! try guessing a lower number.")