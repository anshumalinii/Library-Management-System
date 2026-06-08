# Library Management System

library = []

while True:
    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Remove Book")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        book = input("Enter Book Name: ")
        library.append(book)
        print("Book Added Successfully!")

    elif choice == "2":
        if len(library) == 0:
            print("No Books Available!")
        else:
            print("\nAvailable Books:")
            for i, book in enumerate(library, start=1):
                print(f"{i}. {book}")

    elif choice == "3":
        search = input("Enter Book Name to Search: ")

        if search in library:
            print("Book Found!")
        else:
            print("Book Not Found!")

    elif choice == "4":
        remove = input("Enter Book Name to Remove: ")

        if remove in library:
            library.remove(remove)
            print("Book Removed Successfully!")
        else:
            print("Book Not Found!")

    elif choice == "5":
        print("Thank You for Using Library Management System!")
        break

    else:
        print("Invalid Choice!")