list_items=[]
#Get items from the user and append them to the list
while True:
    item=input("Enter an item for the list(or 'done' to finish):")
    if item=='done':
        break
    list_items.append(item)
#Get a string from the user
    string_item=input("Enter a string item:")
#convert the list and string to tuple
    tuple_items=tuple(list_items)+(string_item,)
#print the resulting tuple
    print("Tuple items:",tuple_items)
    