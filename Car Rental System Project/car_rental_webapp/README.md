# Minimal Car Rental Web App (Flask + SQLite)

This is a *minimal* web version of your console **Car Rental System**, with a real database.

## Features
- Register/Login (same idea as your console app: **ID-based**, no password)
- View cars
- Rent a car for N days (bill = days × price_per_day)
- See **My Rentals**
- Return a rental
- SQLite database (`car_rental.db`)

## 1) Setup
```bash
cd car_rental_webapp
python -m venv .venv
# Windows:
.venv\Scripts\activate
# Mac/Linux:
source .venv/bin/activate

pip install -r requirements.txt
```

## 2) Seed cars
Option A (quick): open this once in browser:
- `http://127.0.0.1:5000/admin/seed`

Option B (from your old text file):
```bash
python seed_from_txt.py ../car_rental/car_rental_system/data/cars.txt
```

## 3) Run
```bash
python app.py
```
Open:
- `http://127.0.0.1:5000/`

## Database tables
- `customers` (id, name)
- `cars` (id, name, price_per_day, is_available)
- `rentals` (id, customer_id, car_id, days, total_bill, rented_at, returned_at)

## Next upgrades (optional)
- Add password hashing (Werkzeug)
- Admin page to add/edit cars
- Search/filter cars
- Proper migrations (Flask-Migrate)


### Updating / Resetting DB
If you updated the app and get DB errors, open `/admin/reset` once to recreate tables and seed cars.
