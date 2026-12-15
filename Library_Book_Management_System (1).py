# SLIIT CONNECT - SIF015 Computer Science
# Python Programming Assignment
# Library Book Management System

books = []


def find_book(book_id):
    """Return the book with the given ID, or None if it does not exist."""
    for book in books:
        if book["book_id"].lower() == book_id.lower():
            return book
    return None


def add_book():
    print("\n--- ADD BOOK ---")
    book_id = input("Enter Book ID: ").strip()
    title = input("Enter Book Title: ").strip()
    author = input("Enter Author Name: ").strip()

    if not book_id or not title or not author:
        print("Error: Book ID, title and author are required.")
        return

    if find_book(book_id) is not None:
        print("Error: A book with this ID already exists.")
        return

    books.append({
        "book_id": book_id,
        "title": title,
        "author": author,
        "status": "Available"
    })
    print("Book added successfully!")


def view_books():
    print("\n--- ALL BOOKS ---")
    if not books:
        print("No books found.")
        return

    for book in books:
        print("-" * 35)
        print("Book ID :", book["book_id"])
        print("Title   :", book["title"])
        print("Author  :", book["author"])
        print("Status  :", book["status"])
    print("-" * 35)


def search_book():
    print("\n--- SEARCH BOOK ---")
    book_id = input("Enter Book ID to search: ").strip()
    book = find_book(book_id)

    if book is None:
        print("Book not found.")
    else:
        print("Book found!")
        print("Book ID :", book["book_id"])
        print("Title   :", book["title"])
        print("Author  :", book["author"])
        print("Status  :", book["status"])


def issue_book():
    print("\n--- ISSUE BOOK ---")
    book_id = input("Enter Book ID to issue: ").strip()
    book = find_book(book_id)

    if book is None:
        print("Book not found.")
    elif book["status"] == "Available":
        book["status"] = "Issued"
        print("Book issued successfully!")
    else:
        print("This book is already issued.")


def return_book():
    print("\n--- RETURN BOOK ---")
    book_id = input("Enter Book ID to return: ").strip()
    book = find_book(book_id)

    if book is None:
        print("Book not found.")
    elif book["status"] == "Issued":
        book["status"] = "Available"
        print("Book returned successfully!")
    else:
        print("This book is already available.")


def count_books():
    available = 0
    issued = 0

    for book in books:
        if book["status"] == "Available":
            available += 1
        elif book["status"] == "Issued":
            issued += 1

    print("\n--- BOOK COUNT ---")
    print("Total Books     :", len(books))
    print("Available Books :", available)
    print("Issued Books    :", issued)


def main():
    while True:
        print("\n" + "=" * 38)
        print("      LIBRARY BOOK MANAGEMENT")
        print("=" * 38)
        print("1. Add Book")
        print("2. View Books")
        print("3. Search Book")
        print("4. Issue Book")
        print("5. Return Book")
        print("6. Count Available Books")
        print("7. Exit")

        choice = input("Enter your choice (1-7): ").strip()

        if choice == "1":
            add_book()
        elif choice == "2":
            view_books()
        elif choice == "3":
            search_book()
        elif choice == "4":
            issue_book()
        elif choice == "5":
            return_book()
        elif choice == "6":
            count_books()
        elif choice == "7":
            print("Thank you for using the Library Book Management System.")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 7.")


if __name__ == "__main__":
    main()
