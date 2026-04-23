import uuid

class Item:
    def __init__ (self, id=None, condition = 0):
        self.id = id if id else uuid.uuid4().int
        self.condition = condition

    def get_category(self):
        return "Item"
    
    def __str__ (self):
        return f"An object of type {self.get_category()} with id {self.id}."
    
    def condition_description(self):
        if self.condition == 0:
            return "It's mush, and not even good mush"
        if self.condition > 0 and self.condition <= 1:
            return "The bare minimum (no bears included)"
        if self.condition > 1 and self.condition <= 2:
            return "Good quality for 6 dollers from a shady person behind a Wallmart"
        if self.condition > 2 and self.condition <= 3:
            return "Pugachu aproved"
        if self.condition > 3 and self.condition <= 4:
            return "Middler then the middlest of the middle"
        if self.condition > 4 and self.condition < 5:
            return "\"You're tell'in me a shrimp made this?!\""
        if self.condition == 5:
            return "Museum quality"

# f"An object of type Item with id {test_id}."



