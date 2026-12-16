# Book Management System

A Django-based CRUD application for managing books. Users can add, view, edit,
and delete book records.

## Features

- View all books
- Add a new book
- Edit existing book details
- Delete books
- Django admin interface
- Bootstrap-based interface

## Technology Stack

- Python
- Django
- Django REST Framework
- SQLite
- Bootstrap 5

## Book Fields

Each book contains:

- Name
- Author
- Publisher
- Publication year

## Project Structure

```text
Book_Managment/
|-- README.md
|-- .venv/
`-- book_management/
    |-- manage.py
    |-- bookdb
    |-- book_management/
    |   |-- settings.py
    |   |-- urls.py
    |   `-- wsgi.py
    `-- books/
        |-- models.py
        |-- views.py
        |-- forms.py
        |-- urls.py
        |-- migrations/
        `-- templates/books/
```

## Setup on Windows

From the workspace directory:

```powershell
cd D:\Book_Managment
.venv\Scripts\Activate.ps1
cd book_management
python manage.py migrate
python manage.py runserver
```

If PowerShell blocks virtual environment activation, use:

```powershell
.venv\Scripts\activate.bat
```

## Application URLs

With the development server running:

- Books: http://127.0.0.1:8000/books/
- Add a book: http://127.0.0.1:8000/books/add/
- Django admin: http://127.0.0.1:8000/admin/

Edit and delete URLs use the book ID:

- http://127.0.0.1:8000/books/edit/1/
- http://127.0.0.1:8000/books/delete/1/

## Database

The project currently uses SQLite, with `bookdb` configured as the database name.
Apply model changes with:

```powershell
python manage.py makemigrations
python manage.py migrate
```

## Django Admin

Create an administrator account:

```powershell
python manage.py createsuperuser
```

Then visit http://127.0.0.1:8000/admin/ and sign in with the credentials.

## Development Notes

- Django development mode should not be used in production.
- Keep `DEBUG = False` and configure `ALLOWED_HOSTS` before deploying.
- Replace the development secret key and any database credentials with environment
  variables for a production deployment.
