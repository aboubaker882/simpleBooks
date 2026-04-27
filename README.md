# SimpleBooks — Django Project

A Django e-commerce bookstore application, following the same workshop structure as SimpliCulinary (Ateliers 1–5) but themed around books.

## Project Structure

SimpleBooks/
├── backend/          # Django configuration (settings, urls)
├── base/             # Core app (home page, base template)
├── products/         # Book catalogue (Book, Category models, generic views, admin)
├── cart/             # Shopping cart (session + authenticated user)
├── orders/           # Order management (Checkout, OrderConfirmation)
├── users/            # Authentication (CustomUser, signup, login)
├── templates/        # Global HTML templates (Bootstrap 5)
├── static/           # Static files
├── media/            # Uploaded images
└── manage.py

## Getting Started


python -m venv venv

venv\Scripts\activate

pip install django pillow faker django-crispy-forms crispy-bootstrap5 mysqlclient

python manage.py migrate

python manage.py fake_data

python manage.py createsuperuser

python manage.py runserver

## URLs

| Page             | URL                              |
|------------------|----------------------------------|
| Home             | http://127.0.0.1:8000/           |
| Book Catalogue   | http://127.0.0.1:8000/products/  |
| Cart             | http://127.0.0.1:8000/cart/      |
| Checkout         | http://127.0.0.1:8000/orders/checkout/ |
| Sign Up          | http://127.0.0.1:8000/users/signup/ |
| Login            | http://127.0.0.1:8000/users/login/ |
| Admin            | http://127.0.0.1:8000/admin/     |