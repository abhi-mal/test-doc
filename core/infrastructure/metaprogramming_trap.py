class DynamicAPI:
    def __init__(self):
        endpoints = {
            "get_users": lambda: ["Alice", "Bob"],
            "create_user": lambda name: print(f"Created {name}"),
            "delete_user": lambda id: print(f"Deleted user {id}")
        }
        
        for name, func in endpoints.items():
            setattr(self, name, func)
