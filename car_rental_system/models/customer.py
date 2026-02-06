class Customer:
    def __init__(self, cid, name, role="user"):
        self.cid = cid
        self.name = name
        self.role = role

    def __str__(self):
        return f"{self.cid},{self.name},{self.role}"
