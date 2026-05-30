strings=[]
while True:
    string=input("Enter a string(or 'exit' to quit):")
    if string=='exit':
        break
    strings.append(string)
capitalized_words=[word.capitalize() for word in strings]
print("Capitalized words:",capitalized_words)
    