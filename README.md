# Multi-tenant Commerce API (Django + DRF)

This project is a minimal multi-tenant ecommerce API built with Django and Django REST Framework.

## Features
- Tenant-aware middleware using the `X-Tenant-Slug` or `X-Tenant-Id` headers
- CRUD APIs for tenants, products, and orders
- Orders include nested line items

## Quickstart

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## API Usage

Include one of these headers with every `/api/` request:

- `X-Tenant-Slug: <tenant-slug>`
- `X-Tenant-Id: <tenant-id>`

Example:

```bash
curl -H "X-Tenant-Slug: acme" http://localhost:8000/api/products/
```
