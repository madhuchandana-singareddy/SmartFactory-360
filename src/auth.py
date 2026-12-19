USERS = {
    "admin": {
        "password": "admin123",
        "role": "Admin"
    },
    "supply_manager": {
        "password": "supply123",
        "role": "Supply Chain Manager"
    },
    "inventory_manager": {
        "password": "inventory123",
        "role": "Inventory Manager"
    },
    "procurement_manager": {
        "password": "procurement123",
        "role": "Procurement Manager"
    }
}


def login(username, password):
    user = USERS.get(username)

    if user and user["password"] == password:
        return {
            "username": username,
            "role": user["role"]
        }

    return None