# LocalLibrary — Django catalogue application

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE) ![Django](https://img.shields.io/badge/Django-5.0-092E20) ![Python](https://img.shields.io/badge/python-3.10%2B-blue)

A small but complete Django 5 application that manages a library catalogue: books, their
authors and genres, and the individual physical copies. It grew out of the MDN *LocalLibrary*
tutorial and is now a working reference app with models, admin, views, templates and tests.

## Features

- **Models** — `Author`, `Genre`, `Book` and `BookInstance` (a UUID-keyed copy with a loan
  status), with a committed migration.
- **Admin** — every model is registered; books show their copies inline and copies are
  filterable by status and due date.
- **Views & templates** — a home page with catalogue counts, a paginated book list, a book
  detail page (with its copies) and the same for authors.
- **Tests** — model and view tests that run against a temporary database.

## Requirements

- Python 3.10+
- Django 5.0 (see `requirements.txt`)

```bash
python -m pip install -r requirements.txt
```

## Run locally

```bash
python manage.py migrate
python manage.py createsuperuser   # optional, for the admin
python manage.py runserver
```

Then open:

- <http://127.0.0.1:8000/> — the catalogue home page
- <http://127.0.0.1:8000/books/> — book list
- <http://127.0.0.1:8000/authors/> — author list
- <http://127.0.0.1:8000/admin/> — admin (after `createsuperuser`)

The database file (`db.sqlite3`) is created on first migrate and is intentionally **not**
tracked in git.

## Run the tests

```bash
python manage.py test
```

CI also runs `python manage.py check` and `makemigrations --check --dry-run`, so the models
and migrations can never drift apart.

## Project structure

```text
locallibrary/
  manage.py
  locallibrary/     # settings, URLs, WSGI/ASGI entry points
  catalog/          # the application
    models.py       # Author, Genre, Book, BookInstance
    admin.py        # admin registration
    views.py        # home + list/detail generic views
    urls.py         # app routes (namespace: catalog)
    migrations/     # 0001_initial
    templates/catalog/   # base, index, book/author list & detail, pagination
    tests.py        # model and view tests
```

## Notes

- `SECRET_KEY` and `DEBUG=True` in `settings.py` are development defaults. Move them to
  environment variables before deploying.
- `ALLOWED_HOSTS` is empty; add your host before running outside local development.

## License

MIT — see [LICENSE](LICENSE). © Roxana Khaleghi
