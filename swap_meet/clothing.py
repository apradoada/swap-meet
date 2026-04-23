from .item import Item

class Clothing(Item):
    def __init__(self, id=None, fabric="Unknown", condition = 0):
        super().__init__(id)
        self.fabric = fabric
        self.condition = condition

    def get_category(self):
        return "Clothing"
    
    def __str__(self):
        parent_string = super().__str__()
        return (f"{parent_string} It is made from {self.fabric} fabric.")



#"An object of type Clothing with id <id value>. It is made from <fabric value> fabric."