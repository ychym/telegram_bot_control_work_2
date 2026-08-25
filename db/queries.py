create_table_books = """
    CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        book_id INTEGER,
        name TEXT NOT NULL,
        author TEXT
    )
"""
insert_book = "INSERT INTO books (book_id, name, author) VALUES (?, ?, ?)"

select_book = """
                        SELECT b.book_id, b.name, b.author, b2.genre 
                        FROM books b 
                        INNER JOIN book_details b2 on b.book_id = b2.book_id;
"""

create_table_book_details = """
    CREATE TABLE IF NOT EXISTS book_details (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        book_id INTEGER,
        genre TEXT
    )
"""

insert_book_details = 'INSERT INTO book_details (book_id, genre) VALUES (?, ?)'