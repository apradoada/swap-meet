from .item import Item

class Decor(Item):

    def __init__(self, id=None, width=0, length=0, condition = 0):
        super().__init__(id)
        self.width = width
        self.length = length
        self.condition = condition

    def get_category(self):
        return "Decor"
    
    def __str__(self):
        parent_string = super().__str__()
        return (f"{parent_string} It takes up a {self.width} by {self.length} sized space.")

# `"An object of type Decor with id <id value>. It takes up a <width value> by <length value> sized space."`