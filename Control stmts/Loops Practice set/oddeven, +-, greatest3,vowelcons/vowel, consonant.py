a=input("Enter a letter:")
lcv=(a=='a' or a=='e' or a=='i' or a=='o' or a=='u')
ucv=(a=='A' or a=='E' or a=='I' or a=='O' or a=='U')
if lcv or ucv:
    print("The given letter is a vowel.")
else:
    print("The given letter is a consonant.")
    