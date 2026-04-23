from .item import Item

class Electronics(Item):
    def __init__(self, id=None, type="Unknown", condition = 0):
        super().__init__(id)
        self.type = type
        self.condition = condition

    def get_category(self):
        return "Electronics"
    
    def __str__(self):
        parent_string = super().__str__()
        return (f"{parent_string} This is a {self.type} device.")




# This is a <type value> device."`