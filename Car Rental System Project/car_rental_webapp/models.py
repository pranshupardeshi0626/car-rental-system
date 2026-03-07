from __future__ import annotations

from datetime import datetime
from flask_sqlalchemy import SQLAlchemy


db = SQLAlchemy()


class Customer(db.Model):
    __tablename__ = "customers"

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    phone = db.Column(db.String(20), nullable=False)
    city = db.Column(db.String(120), nullable=False)
    address = db.Column(db.String(300), nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    rentals = db.relationship("Rental", back_populates="customer", cascade="all, delete-orphan")


class Car(db.Model):
    __tablename__ = "cars"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    image_filename = db.Column(db.String(200), nullable=True)
    price_per_day = db.Column(db.Integer, nullable=False)
    is_available = db.Column(db.Boolean, nullable=False, default=True)

    rentals = db.relationship("Rental", back_populates="car")


class Rental(db.Model):
    __tablename__ = "rentals"

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    customer_id = db.Column(db.Integer, db.ForeignKey("customers.id"), nullable=False)
    car_id = db.Column(db.Integer, db.ForeignKey("cars.id"), nullable=False)

    days = db.Column(db.Integer, nullable=False)
    total_bill = db.Column(db.Integer, nullable=False)
    rented_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    returned_at = db.Column(db.DateTime, nullable=True)

    customer = db.relationship("Customer", back_populates="rentals")
    car = db.relationship("Car", back_populates="rentals")

    @property
    def is_returned(self) -> bool:
        return self.returned_at is not None

    def mark_returned(self) -> None:
        if self.returned_at is None:
            self.returned_at = datetime.utcnow()
