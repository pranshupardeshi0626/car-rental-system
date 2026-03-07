from __future__ import annotations

import os
import re
from datetime import datetime

from flask import Flask, flash, redirect, render_template, request, session, url_for
from werkzeug.security import check_password_hash, generate_password_hash

from models import Car, Customer, Rental, db


def password_strength_message(password: str) -> str | None:
    suggestions: list[str] = []
    if len(password) < 8:
        suggestions.append("at least 8 characters")
    if not re.search(r"[A-Z]", password):
        suggestions.append("one uppercase letter")
    if not re.search(r"[a-z]", password):
        suggestions.append("one lowercase letter")
    if not re.search(r"\d", password):
        suggestions.append("one number")
    if not re.search(r"[^A-Za-z0-9]", password):
        suggestions.append("one special character")

    if not suggestions:
        return None
    if len(suggestions) == 1:
        return f"Weak password. Use {suggestions[0]}."
    return "Weak password. Use " + ", ".join(suggestions[:-1]) + f", and {suggestions[-1]}."


def seed_cars() -> None:
    if Car.query.count() > 0:
        return

    cars = [
        Car(id=1, name="Maruti Swift", image_filename="swift.webp", price_per_day=2500, is_available=True),
        Car(id=2, name="Wagon R", image_filename="wagonr.webp", price_per_day=2200, is_available=True),
        Car(id=3, name="Hyundai Creta", image_filename="creta.webp", price_per_day=3500, is_available=True),
        Car(id=4, name="Hyundai i10", image_filename="i10.webp", price_per_day=2000, is_available=True),
        Car(id=5, name="Honda City", image_filename="city.webp", price_per_day=3200, is_available=True),
        Car(id=6, name="Hyundai Venue", image_filename="venue.webp", price_per_day=3000, is_available=True),
        Car(id=7, name="Mahindra Thar", image_filename="thar.webp", price_per_day=4000, is_available=True),
    ]
    db.session.add_all(cars)
    db.session.commit()


def create_app() -> Flask:
    app = Flask(__name__)
    app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev-secret-key-change-me")
    app.config["SQLALCHEMY_DATABASE_URI"] = os.environ.get("DATABASE_URL", "sqlite:///car_rental.db")
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)

    with app.app_context():
        db.create_all()
        seed_cars()

    def current_user() -> Customer | None:
        customer_id = session.get("customer_id")
        if not customer_id:
            return None
        return db.session.get(Customer, customer_id)

    def require_login():
        if current_user() is None:
            flash("Please login first.")
            return redirect(url_for("login"))
        return None

    @app.get("/")
    def index():
        cars = Car.query.order_by(Car.id.asc()).all()
        return render_template("index.html", cars=cars, user=current_user())

    @app.route("/register", methods=["GET", "POST"])
    def register():
        if request.method == "POST":
            name = request.form.get("name", "").strip()
            email = request.form.get("email", "").strip().lower()
            phone = request.form.get("phone", "").strip()
            city = request.form.get("city", "").strip()
            address = request.form.get("address", "").strip()
            password = request.form.get("password", "")

            if not all([name, email, phone, city, address, password]):
                flash("All fields are required.")
                return redirect(url_for("register"))

            if Customer.query.filter_by(email=email).first():
                flash("Email already registered. Please login.")
                return redirect(url_for("login"))

            password_message = password_strength_message(password)
            if password_message:
                flash(password_message)
                return redirect(url_for("register"))

            customer = Customer(
                name=name,
                email=email,
                phone=phone,
                city=city,
                address=address,
                password_hash=generate_password_hash(password),
            )
            db.session.add(customer)
            db.session.commit()

            session["customer_id"] = customer.id
            flash("Registered successfully.")
            return redirect(url_for("index"))

        return render_template("register.html", user=current_user())

    @app.route("/login", methods=["GET", "POST"])
    def login():
        if request.method == "POST":
            email = request.form.get("email", "").strip().lower()
            password = request.form.get("password", "")

            user = Customer.query.filter_by(email=email).first() if email else None
            if not user or not check_password_hash(user.password_hash, password):
                flash("Invalid email or password.")
                return redirect(url_for("login"))

            session["customer_id"] = user.id
            flash("Logged in successfully.")
            return redirect(url_for("index"))

        return render_template("login.html", user=current_user())

    @app.get("/logout")
    def logout():
        session.pop("customer_id", None)
        flash("Logged out.")
        return redirect(url_for("index"))

    @app.route("/rent/<int:car_id>", methods=["GET", "POST"])
    def rent(car_id: int):
        gate = require_login()
        if gate:
            return gate

        car = Car.query.get_or_404(car_id)
        if request.method == "POST":
            days_raw = request.form.get("days", "").strip()
            try:
                days = int(days_raw)
                if days <= 0:
                    raise ValueError
            except ValueError:
                flash("Days must be a positive number.")
                return redirect(url_for("rent", car_id=car_id))

            if not car.is_available:
                flash("Car is not available right now.")
                return redirect(url_for("index"))

            user = current_user()
            assert user is not None
            total = days * car.price_per_day
            car.is_available = False
            rental = Rental(
                customer_id=user.id,
                car_id=car.id,
                days=days,
                total_bill=total,
                rented_at=datetime.utcnow(),
            )
            db.session.add(rental)
            db.session.commit()

            flash(f"Rented {car.name} for {days} day(s). Bill: ₹{total}")
            return redirect(url_for("my_rentals"))

        return render_template("rent.html", car=car, user=current_user())

    @app.post("/return/<int:rental_id>")
    def return_car(rental_id: int):
        gate = require_login()
        if gate:
            return gate

        user = current_user()
        assert user is not None
        rental = Rental.query.get_or_404(rental_id)
        if rental.customer_id != user.id:
            flash("You can only return your own rentals.")
            return redirect(url_for("my_rentals"))
        if rental.is_returned:
            flash("This rental is already returned.")
            return redirect(url_for("my_rentals"))

        rental.mark_returned()
        rental.car.is_available = True
        db.session.commit()
        flash("Returned successfully.")
        return redirect(url_for("my_rentals"))

    @app.get("/my-rentals")
    def my_rentals():
        gate = require_login()
        if gate:
            return gate

        user = current_user()
        assert user is not None
        rentals = (
            Rental.query.filter_by(customer_id=user.id)
            .order_by(Rental.rented_at.desc())
            .all()
        )
        return render_template("my_rentals.html", rentals=rentals, user=user)

    @app.get("/admin/seed")
    def seed():
        seed_cars()
        flash("Cars are ready.")
        return redirect(url_for("index"))

    @app.get("/admin/reset")
    def reset_db():
        db.drop_all()
        db.create_all()
        seed_cars()
        flash("Database reset and cars added.")
        return redirect(url_for("index"))

    @app.get("/admin/customers")
    def admin_customers():
        customers = Customer.query.order_by(Customer.created_at.desc()).all()
        return render_template("admin_customers.html", customers=customers, user=current_user())

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
