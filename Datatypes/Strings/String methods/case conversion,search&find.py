str="welcome To python"
#1.case conversion
print(str.upper())
print(str.lower())
#entire 1 st letter capital change
print(str.title())
#first letter alone 
print(str.capitalize())
print(str.swapcase())

#str="welcome To python"
#2.Searching & Finding
#first occurence if nothing return-1
print(str.find('z'))
#same as find if nothying error show
print(str.index('p'))
print(str.count('o'))
print(str.startswith('py'))
print(str.endswith('on'))