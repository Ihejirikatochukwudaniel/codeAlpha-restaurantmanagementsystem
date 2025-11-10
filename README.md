# Restaurant Management System

A Django-based restaurant management system that handles orders, tables, reservations, and inventory.

## Features

- Menu management
- Table management and reservations
- Order processing
- Inventory tracking
- Daily sales reporting
- Admin access panel

## Setup

1. Create and activate virtual environment:
```bash
python -m venv venv
.\venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run migrations:
```bash
python manage.py makemigrations
python manage.py migrate
```

4. Create superuser:
```bash
python manage.py createsuperuser
```

5. Run the development server:
```bash
python manage.py runserver
```

## API Endpoints

- `/api/menu-items/` - Menu items CRUD
- `/api/tables/` - Tables management
  - `/api/tables/available/` - List available tables
- `/api/reservations/` - Table reservations
- `/api/orders/` - Order management
  - `/api/orders/daily-sales/` - View daily sales report
- `/api/inventory/` - Inventory management
  - `/api/inventory/low-stock/` - View low stock items

## Admin Panel

Access the admin panel at `/admin/` to manage all aspects of the restaurant system.