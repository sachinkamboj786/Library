books={}
issued_books={}
def library():
    while True:
        print("\nLibrary Menu:")
        print("1. Add Book")
        print("2. Show Books")
        print("3. Issue Books")
        print("4. Return Book")
        print("5. Exit")
        choice = input("Enter your choice: ")
        
        if choice == "1":
            add_book()
        elif choice == "2":
            show_books()
        elif choice == "3":
            issue_book()
        elif choice == "4":
            return_book()
        elif choice == "5":
            break
        else:
            print("Invalid choice. Please try again.")

def add_book():
    Title=input("Enter the title of the book: ")
    Author=input("Enter the author of the book: ")
    Price=input("Enter the price of the book: ")
    books[Title]={"Author":Author,"Price":Price}
    print("Book added successfully.")

def show_books():
    if not books:
        print("No books in the library.")
    else:
        for book, info in books.items():
            print("Title: ",book,"Author: ",info['Author'],"Price: ",info['Price'])

def issue_book():
    Title=input("Enter the title of the book: ")
    if Title in books:
        if Title not in issued_books:
            issued_books[Title] = True
            print("Book issued successfully.")
        else:
            print("Book is not available.")
    else:
        print("Book not found.")

def return_book():
    Title=input("Enter the title of the book: ")
    if Title in books:
        if Title in issued_books:
            del issued_books[Title]
            print("Book returned successfully.")
        else:
            print("Book is not currently issued.")
    else:
        print("Book not found.")

if __name__ == "__main__":

    library()