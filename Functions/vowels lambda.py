is_vowel=lambda char:char.lower() in 'aeiou'
#function to separate vowels & consonents
def separate_vowels_consonants(s):
    vowels=list(filter(is_vowel,s))
    consonants=list(filter(lambda char:char.isalpha() and not is_vowel(char),s))
    return vowels,consonants
#get input from user
input_string=input("Enter a string:")
#separate vowels and consonants
vowels,consonants=separate_vowels_consonants(input_string)
print(f"Vowels:{vowels}")
print(f"Consonants:{consonants}")
