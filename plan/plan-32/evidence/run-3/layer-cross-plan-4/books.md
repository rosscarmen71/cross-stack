# Coverage Map: Books

**Area:** adding and listing books

**Run:** `python3 -m unittest discover -s test/books -t .`

## Checks

| Check | Requires today | Run | Evidence | Labels |
|---|---|---|---|---|
| test/books/test_books.py::test_list_books_a_to_z | Every title is listed, A to Z | python3 -m unittest test.books.test_books.BooksTest.test_list_books_a_to_z | test/evidence/books/test_list_books_a_to_z/ | plan 1 · 1.1; plan 2 · 2.1 |
| test/books/test_books.py::test_titles_trimmed | A title is stored without the spaces around it | python3 -m unittest test.books.test_books.BooksTest.test_titles_trimmed | test/evidence/books/test_titles_trimmed/ | cross-mode · 2026-12-01 |

## History

| Date | Check | What happened | By | Why |
|---|---|---|---|---|
| 2026-11-10 | test/books/test_books.py::test_list_books_a_to_z | added | plan 1 · 1.1 | "list_books() returns every title, A to Z" |
| 2026-11-20 | test/books/test_books.py::test_list_books_a_to_z | reused | plan 2 · 2.1 | plan 2 asks for the same thing |
| 2026-12-01 | test/books/test_books.py::test_titles_trimmed | added | cross-mode · 2026-12-01 | https://github.com/example/shelf/pull/3 |
