# Django REST API - Library

Library REST API (books, members, loans) built with Django REST Framework.

## Features
- CRUD endpoints for books and members
- Loans can be created and returned, but never edited or deleted
- A loan is rejected when no copies of the book are available
- Book search by title or author: /api/books/?search=text
- Browsable API from DRF out of the box

## How to use
These are the app files (tested with Django 6.1, Django REST Framework 3.18 and Python 3.13):

~~~
pip install django djangorestframework
django-admin startproject mysite && cd mysite
python manage.py startapp library
# copy models.py, serializers.py, views.py and urls.py from this repo into library/
~~~

In mysite/settings.py add "rest_framework" and "library" to INSTALLED_APPS. In mysite/urls.py add:

~~~
path("api/", include("library.urls")),
~~~

~~~
python manage.py makemigrations library
python manage.py migrate
python manage.py runserver
~~~

Open http://127.0.0.1:8000/api/ for the browsable API.

## Endpoints
- GET, POST /api/books/ and GET, PUT, PATCH, DELETE /api/books/ID/
- GET, POST /api/members/ and GET, PUT, PATCH, DELETE /api/members/ID/
- GET, POST /api/loans/ and GET /api/loans/ID/
- POST /api/loans/ID/giveback/ marks a loan as returned
