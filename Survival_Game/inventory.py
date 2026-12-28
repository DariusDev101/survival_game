

class Inventory:
    def __init__(self, coconut=0, banana=0, mango=0):
        self.coconut = coconut
        self.banana = banana
        self.mango = mango

    def default_inventory(self):
        self.coconut = 0
        self.banana = 0
        self.mango = 0
