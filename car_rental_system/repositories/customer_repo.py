from models.customer import Customer

FILE = "data/customers.txt"   # ✅ correct file name

def get_customers():          # ✅ plural (IMPORTANT)
    users = []
    try:
        with open(FILE, "r") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                cid, name, role = line.split(",")
                users.append(Customer(cid, name, role))
    except FileNotFoundError:
        pass
    return users

def save_customer(customer: Customer):
    with open(FILE, "a") as f:
        f.write(str(customer) + "\n")
