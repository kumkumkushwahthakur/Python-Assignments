

CREATE DATABASE library_db;

USE library_db;

CREATE TABLE books (
    id INT PRIMARY KEY,
    title VARCHAR(100),
    author VARCHAR(100)
);

CREATE TABLE members (
    id INT PRIMARY KEY,
    name VARCHAR(100)
);

CREATE TABLE loans (
    member_id INT,
    book_id INT,
    FOREIGN KEY (member_id) REFERENCES members(id),
    FOREIGN KEY (book_id) REFERENCES books(id)
);

INSERT INTO books VALUES
(1, 'Harry Potter', 'J.K. Rowling'),
(2, 'The Alchemist', 'Paulo Coelho'),
(3, 'Wings of Fire', 'A.P.J. Abdul Kalam'),
(4, 'The Hobbit', 'J.R.R. Tolkien');

INSERT INTO members VALUES
(1, 'Asha'),
(2, 'Rohit'),
(3, 'Kabir');

INSERT INTO loans VALUES
(1, 2),
(2, 1),
(1, 3);

SELECT * FROM books;
SELECT * FROM members;
SELECT * FROM loans;

SELECT members.name, books.title
FROM loans
JOIN members ON loans.member_id = members.id
JOIN books ON loans.book_id = books.id;
