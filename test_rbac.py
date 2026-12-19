from src.auth import login
from src.permissions import get_permissions, has_permission

print("RBAC TEST STARTED")

users = [
    ("admin", "admin123"),
    ("supply_manager", "supply123"),
    ("inventory_manager", "inventory123"),
    ("procurement_manager", "procurement123"),
]

for username, password in users:
    user = login(username, password)

    if user:
        print(f"\nLogin successful: {user['username']}")
        print("Role:", user["role"])
        print("Permissions:", get_permissions(user["role"]))
    else:
        print(f"\nLogin failed: {username}")

print("\nPermission checks:")
print(
    "Admin can manage users:",
    has_permission("Admin", "manage_users")
)
print(
    "Inventory Manager can manage procurement:",
    has_permission("Inventory Manager", "manage_procurement")
)
print(
    "Procurement Manager can view supplier data:",
    has_permission("Procurement Manager", "view_supplier_data")
)