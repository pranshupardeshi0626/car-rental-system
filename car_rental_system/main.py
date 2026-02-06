from services.auth_service import login, register
from services.car_service import show_cars, rent_car, return_car
from services.rental_service import create_rental
from utils.exceptions import InvalidLoginError, CarNotAvailableError

print("=== CAR RENTAL SYSTEM ===")

user = None
while not user:
    print("\n1. Login")
    print("2. Register")
    ch = input("Choice: ")

    try:
        if ch == "1":
            cid = input("Enter ID: ")
            user = login(cid)

        elif ch == "2":
            cid = input("Create ID: ")
            name = input("Name: ")
            user = register(cid, name)

        else:
            print("Invalid choice")

    except InvalidLoginError as e:
        print(e)
    except Exception as e:
        print("Error:", e)

while True:
    print("\n1. View Cars")
    print("2. Rent Car")
    print("3. Return Car")
    print("4. Exit")

    c = input("Choice: ")

    if c == "1":
        for car in show_cars():
            print(car)

    elif c == "2":
        try:
            car_id = int(input("Car ID: "))
            days = int(input("Days: "))
            car = rent_car(car_id)          # may raise CarNotAvailableError
            bill = create_rental(car, user, days)
            print("Bill: ₹", bill)

        except CarNotAvailableError as e:
            print(e)
        except ValueError:
            print("Please enter valid numbers")
        except Exception as e:
            print("Error:", e)

    elif c == "3":
        try:
            car_id = int(input("Car ID: "))
            return_car(car_id)
            print("Returned successfully")
        except ValueError:
            print("Please enter a valid car id")
        except Exception as e:
            print("Error:", e)

    elif c == "4":
        print("Bye!")
        break

    else:
        print("Invalid choice")
