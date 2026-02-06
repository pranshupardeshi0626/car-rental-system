from models.rental import Rental

FILE = "data/rentals.txt"

def save_rental(rental):
    with open(FILE, "a") as f:
        f.write(str(rental) + "\n")
