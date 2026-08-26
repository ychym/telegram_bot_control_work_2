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
                        INNER JOIN books_detail b2 on b.book_id = b2.book_id;
"""

create_table_books_detail = """
    CREATE TABLE IF NOT EXISTS books_detail (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        book_id INTEGER,
        genre TEXT
    )
"""

insert_books_detail = 'INSERT INTO books_detail (book_id, genre) VALUES (?, ?)'