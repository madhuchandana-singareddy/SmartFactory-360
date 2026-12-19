ROLE_PERMISSIONS = {
    "Admin": [
        "view_all",
        "manage_users",
        "view_analytics",
        "manage_inventory",
        "manage_procurement",
        "view_supplier_data",
        "use_chatbot"
    ],

    "Supply Chain Manager": [
        "view_all",
        "view_analytics",
        "manage_inventory",
        "manage_procurement",
        "view_supplier_data",
        "use_chatbot"
    ],

    "Inventory Manager": [
        "view_inventory",
        "manage_inventory",
        "view_analytics",
        "use_chatbot"
    ],

    "Procurement Manager": [
        "view_procurement",
        "manage_procurement",
        "view_supplier_data",
        "view_analytics",
        "use_chatbot"
    ]
}


def has_permission(role, permission):
    permissions = ROLE_PERMISSIONS.get(role, [])
    return permission in permissions


def get_permissions(role):
    return ROLE_PERMISSIONS.get(role, [])