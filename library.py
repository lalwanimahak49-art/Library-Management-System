import sqlite3

# Connect to database (creates if it doesn't exist)
conn = sqlite3.connect('library.db')
cursor = conn.cursor()

# Create table
cursor.execute('''
CREATE TABLE IF NOT EXISTS books (
    book_id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    author TEXT NOT NULL,
    year INTEGER,
    available INTEGER DEFAULT 1
)
''')

# Add Book
def add_book(title, author, year):
    cursor.execute("INSERT INTO books (title, author, year) VALUES (?, ?, ?)", (title, author, year))
    conn.commit()
    print("Book added!")

# View All Books
def view_books():
    cursor.execute("SELECT * FROM books")
    for book in cursor.fetchall():
        print(book)

# Search Book
def search_books(title):
    cursor.execute("SELECT * FROM books WHERE title LIKE ?", ('%' + title + '%',))
    for book in cursor.fetchall():
        print(book)

# Update Book
def update_book(book_id, title, author, year):
    cursor.execute("UPDATE books SET title=?, author=?, year=? WHERE book_id=?", (title, author, year, book_id))
    conn.commit()
    print("Book updated!")

# Delete Book
def delete_book(book_id):
    cursor.execute("DELETE FROM books WHERE book_id=?", (book_id,))
    conn.commit()
    print("Book deleted!")

# Menu
while True:
    print("\n--- Library Menu ---")
    print("1. Add Book")
    print("2. View All Books")
    print("3. Search Book by Title")
    print("4. Update Book")
    print("5. Delete Book")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    if choice == '1':
        title = input("Enter title: ")
        author = input("Enter author: ")
        year = int(input("Enter year: "))
        add_book(title, author, year)

    elif choice == '2':
        view_books()

    elif choice == '3':
        title = input("Enter title to search: ")
        search_books(title)

    elif choice == '4':
        book_id = int(input("Enter book ID: "))
        title = input("Enter new title: ")
        author = input("Enter new author: ")
        year = int(input("Enter new year: "))
        update_book(book_id, title, author, year)

    elif choice == '5':
        book_id = int(input("Enter book ID to delete: "))
        delete_book(book_id)

    elif choice == '6':
        break

    else:
        print("Invalid choice.")

conn.close()