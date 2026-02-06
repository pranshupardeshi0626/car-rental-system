from models.car import Car

FILE = "data/cars.txt"

def get_all_cars():
    cars = []
    try:
        with open(FILE, "r") as f:
            for line in f:
                car_id, name, price, status = line.strip().split(",")
                cars.append(Car(int(car_id), name, int(price), status=="Available"))
    except FileNotFoundError:
        pass
    return cars

def save_all_cars(cars):
    with open(FILE, "w") as f:
        for car in cars:
            f.write(str(car) + "\n")
