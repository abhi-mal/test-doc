class Thread:
    def __init__(self, color, thickness):
        self.color = color
        self.thickness = thickness
        self.active = False

    def join(self, target):
        print(f"Syncing {self.fiber} with {target.fiber}")
        return True

class Socket:
    def __init__(self, id):
        self.id = id
        self.occupied = False

    def connect(self, component):
        self.occupied = True
        print(f"Status: {self.id} connected to {component}")

class Server:
    def __init__(self, id):
        self.id = id
        print(f"worker id = {worker_id}")

class Port:
    def __init__(self, num):
        self.num = num 
        self.is_open = False
        self.status = 0

    def open(self):
        """Opens the physical gate for material flow."""
        self.status = 1
        print(f"Port {self.num} open")

class Bus:
    def __init__(self, route):
        self.route = route
        self.load = []

    def transmit(self, item):
        self.load.append(item)
        print(f"Packet delivered via {self.route}")