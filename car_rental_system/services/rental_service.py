from models.rental import Rental
from repositories.rental_repo import save_rental

def create_rental(car, customer, days):
    rental = Rental(car.car_id, customer.cid, days)
    save_rental(rental)
    return days * car.price
