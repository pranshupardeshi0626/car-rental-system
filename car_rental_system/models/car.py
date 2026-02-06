class Car:
    def __init__(self, car_id, name, price, available=True):
        self.car_id = car_id
        self.name = name
        self.price = price
        self.available = available

    def __str__(self):
        status = "Available" if self.available else "Rented"
        return f"{self.car_id},{self.name},{self.price},{status}"
