string=input("Enter a string:")
is_palindrome=True
for i in range(len(string)//2):
    if string[i]!=string[len(string)-1-i]:
#string[i] → from the start
#string[len(string)-1-i] → from the end
#len(string) - 1 → last index
#subtract i → move backward
        is_palindrome=False
        break
if is_palindrome:
        print(f"{string} is a palindrome")
else:
        print(f"{string} is not a palindrome")
#Simple Palindrome Words
#madam,level,radar,civic,refer,rotor,kayak,racecar