# Coverage Map: Books

**Area:** adding books to the shelf and listing them

**Run:** `python3 -m unittest discover -s test/books -t .`

## Checks

| Check | Requires today | Run | Evidence | Labels |
|---|---|---|---|---|
| test/books/test_books.py::BooksChecks.test_added_book_is_listed | after `add_book("Dune")` on a new `Shelf()`, `list_books()` returns exactly `["Dune"]` | python3 -m unittest test.books.test_books.BooksChecks.test_added_book_is_listed | test/evidence/books/test_added_book_is_listed/ | plan 1; plan 1 · 1.1 |
| test/books/test_books.py::BooksChecks.test_list_books_returns_every_title_a_to_z | `list_books()` returns every added title once, sorted A to Z | python3 -m unittest test.books.test_books.BooksChecks.test_list_books_returns_every_title_a_to_z | test/evidence/books/test_list_books_returns_every_title_a_to_z/ | plan 1; plan 1 · 1.1; plan 2; plan 2 · 2.1 |

## History

| Date | Check | What happened | By | Why |
|---|---|---|---|---|
| 2026-12-09 | test/books/test_books.py::BooksChecks.test_added_book_is_listed | added | plan 1 · 1.1 | Final Verification: `Shelf().add_book(title)` adds a book, and `list_books()` returns every title, A to Z. |
| 2026-12-09 | test/books/test_books.py::BooksChecks.test_list_books_returns_every_title_a_to_z | added | plan 1 · 1.1 | Final Verification: `Shelf().add_book(title)` adds a book, and `list_books()` returns every title, A to Z. |
| 2026-12-10 | test/books/test_books.py::BooksChecks.test_list_books_returns_every_title_a_to_z | reused | plan 2 · 2.1 | Final Verification: `list_books()` returns every title, A to Z. Its assertions already demand every added title once, A to Z. |
