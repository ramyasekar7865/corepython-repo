library={}
def add_book(title,author,year):
    book={'Title':title,'Author':author,'Year':year}
    library[title]=book
    print(f"title added to library")
def remove_book(title):
    if title in library:
        del library[title]
        print(f"{title} removed from library.")
    else:
        print(f"{title} not found in library.")
def print_library():
    for title,book in library.items():
        print(f'Title:{book["Title"]}, Author:{book["Author"]},Year:{book["Year"]}')
def main():
    while True:
        print("1.Add Book")
        print("2.Remove Book")
        print("3.Print Library")
        print("4.Exit")
        choice=input("Enter your choice:")
        
        if choice=='1':
            title=input("Enter the title:")
            author=input("Enter the author:")
            year=input("Enter the year:")
            add_book(title,author,year)
        elif choice=='2':
            title=input("Enter the title of the book to remove:")
            remove_book(title)
        elif choice=='3':
            print("Library Contents:")
            print_library()
        elif choice=='4':
            print("Existing the Library Program.")
            break
        else:
            print("Invalid choice. Please select a valid option.")
if __name__=="__main__":
    main()