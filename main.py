def create_library():
    return{
        "books":[]
    }
def book_exists(library, title):
    for book in library["books"]:
        if book["title"] == title:
            return True
    return False
def add_book(library, title,author,copies):
    for book in library["books"]:
        if book["title"] == title:
            book["copies"] += copies
            return
    library["books"].append({
        "title": title,
        "author": author,
        "copies": copies
    })
def borrow_book(library, title):
    for book in library["books"]:
        if book["title"] == title:
            if book["copies"] > 0:
                book["copies"] -= 1
                return True
            return False
    return False
def return_book(library,title):
    for book in library["books"]:
        if book["title"] == title:
            book["copies"] += 1
            return True
    return False
def remove_book(library,title):
    for book in library["books"]:
        if book["title"] == title:
            library["books"].remove(book)
            return True
    return False
def total_books(library):
    total = 0
    for book in library["books"]:
        total += book["copies"]
    return total
def available_books(library):
    return list(filter(lambda book: book["copies"] > 0, library["books"]))
def get_title(library):
    return list(map(lambda book: book["title"], library["books"]))
def show_all_books(library):
    if not library["books"]:
        print("Library is empty")
        return
    for book in library["books"]:
        print(f"{book['title']} - {book['author']} - {book['copies']} copies")

library = create_library()

while True:
    print("""
    1. Add book
    2. Borrow book
    3. Return book
    4. Remove book
    5. Show all books
    6. Show available books
    7. Show titles only
    8. Total books
    0. Exit
    """)
    command = input("Enter your choice: ").strip()

    if command == "1":
        title = input("Enter book title: ")
        author = input("Enter book author: ")
        copies = int(input("Enter number of copies: "))
        add_book(library, title, author, copies)
        print("Book added")

    elif command == "2":
        title = input("Enter book title: ")
        if book_exists(library, title):
            print("Book borrowed")
        else:
            print("Book not available")

    elif command == "3":
        title = input("Enter book title: ")
        if return_book(library, title):
            print("Book returned")
        else:
            print("Book not found in library")

    elif command == "4":
        title = input("Enter book title: ")
        if remove_book(library, title):
            print("Book removed")
        else:
            print("Book not found in library")

    elif command == "5":
        show_all_books(library)

    elif command == "6":
        books = available_books(library)
        if books:
            for book in books:
                print(f"{book['title']} - {book['author']} - {book['copies']} copies")
        else:
            print("No books available")

    elif command == "7":
        titles = get_title(library)
        if titles:
            print("Titles:", titles)
        else:
            print("Library is empty")
    elif command == "8":
        print("Total books in library:", total_books(library))


    elif command == "0":
        print("Goodbye!")
        break
    else:
        print("Invalid option, try again!")
