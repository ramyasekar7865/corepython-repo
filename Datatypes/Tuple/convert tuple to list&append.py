#Create a tuple
tuple_items=("apple","banana","cherry")
#Convert the tuple to a list
list_items=list(tuple_items)
#Get items from the user and append them to the list
while True:
    item=input("Enter an item to append to the list(or 'done' to finish):")
    if item=='done':
        break
    list_items.append(item)
#convert the modified list back to a tuple
    updated_tuple=tuple(list_items)
#print the updated tuple
    print(updated_tuple)
#convert string to tuple
    #Get a string from the user
    input_string=input("Enter a string:")
#convert the string to a tuple of characters
#tuple(input_string) → converts each character into a tuple element
    char_tuple=tuple(input_string)
    print("String:",input_string)
    print("Tuple of Characters:",char_tuple)
    