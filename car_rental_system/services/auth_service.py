from repositories.customer_repo import get_customers, save_customer
from models.customer import Customer
from utils.exceptions import InvalidLoginError


def login(cid):
    users = get_customers()
    for user in users:
        if user.cid == cid:
            return user
    raise InvalidLoginError("User not found")


def register(cid, name):
    user = Customer(cid, name)
    save_customer(user)
    return user
def login(cid):
    users = get_customers()
    for u in users:
        if u.cid == cid:
            return u
    raise InvalidLoginError("User not found")
