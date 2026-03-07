"""Seed the SQLite database using your existing text files.

Usage:
  python seed_from_txt.py ../car_rental/car_rental_system/data/cars.txt

You can also run without args and it will try a common relative path.
"""

from __future__ import annotations

import sys
from pathlib import Path

from app import create_app
from models import db, Car


def parse_cars(file_path: Path) -> list[Car]:
    cars: list[Car] = []
    for raw in file_path.read_text(encoding="utf-8").splitlines():
        raw = raw.strip()
        if not raw:
            continue
        car_id, name, price, status = raw.split(",")
        cars.append(
            Car(
                id=int(car_id),
                name=name,
                price_per_day=int(price),
                is_available=(status.strip().lower() == "available"),
            )
        )
    return cars


def main() -> int:
    default = Path(__file__).resolve().parent.parent / "car_rental" / "car_rental_system" / "data" / "cars.txt"
    file_path = Path(sys.argv[1]) if len(sys.argv) > 1 else default

    if not file_path.exists():
        print(f"Cars file not found: {file_path}")
        print("Pass the path as an argument.")
        return 1

    app = create_app()
    with app.app_context():
        # Clear existing cars
        Car.query.delete()
        db.session.commit()

        cars = parse_cars(file_path)
        db.session.add_all(cars)
        db.session.commit()
        print(f"Seeded {len(cars)} cars from {file_path}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
