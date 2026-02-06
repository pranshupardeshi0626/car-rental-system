from repositories.car_repo import get_all_cars, save_all_cars
from utils.exceptions import CarNotAvailableError

def show_cars():
    return get_all_cars()

def rent_car(car_id):
    cars = get_all_cars()
    for car in cars:
        if car.car_id == car_id:
            if not car.available:
                raise CarNotAvailableError("Car already rented")
            car.available = False
            save_all_cars(cars)
            return car
    return None

def return_car(car_id):
    cars = get_all_cars()
    for car in cars:
        if car.car_id == car_id:
            car.available = True
            save_all_cars(cars)
            return
