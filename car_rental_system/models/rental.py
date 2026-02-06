from datetime import datetime

class Rental:
    def __init__(self, car_id, customer_id, days):
        self.car_id = car_id
        self.customer_id = customer_id
        self.days = days
        self.date = datetime.now().strftime("%Y-%m-%d")

    def __str__(self):
        return f"{self.car_id},{self.customer_id},{self.days},{self.date}"
