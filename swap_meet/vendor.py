class Vendor:
    def __init__(self,inventory = None):
        self.inventory = inventory if inventory is not None else []

    def add(self,new_item):
        self.inventory.append(new_item)
        return new_item
    
    def remove(self,item):
        if item in self.inventory:
            self.inventory.remove(item)
            return item
        else:
            return False
        
    def get_by_id(self, id):
        for item in self.inventory:
            if item.id == id:
                return item
            
        return None
    
    def swap_items(self, target_vendor, target_item1, target_item2):
        if target_item2 not in target_vendor.inventory or target_item1 not in self.inventory:
            return False
        self.remove(target_item1) 
        self.add(target_item2)
        target_vendor.remove(target_item2)
        target_vendor.add(target_item1)
        return True
        
    def swap_first_item(self, target_vender):
        if not self.inventory or not target_vender.inventory:
            return False

        self.swap_items(target_vender, self.inventory[0], target_vender.inventory[0])
        return True
    
    def get_by_category(self, category):
        category_list = []
        for item in self.inventory:
            if item.get_category() == category:
                 category_list.append(item)

        return category_list
    
    def get_best_by_category(self, category):
        best_object_list = self.get_by_category(category)

        if len(best_object_list) == 0:
            return None
        
        bestest_item = best_object_list[0]

        for i in best_object_list:
            if i.condition > bestest_item.condition:
                bestest_item = i

        return bestest_item


    def swap_best_by_category(self, other_vendor, their_priority, my_priority):
        their_item = self.get_best_by_category(their_priority)
        my_item = other_vendor.get_best_by_category(my_priority)

        if their_item == None:
            return False
        
        if my_item == None:
            return False

        self.swap_items(other_vendor, their_item, my_item)

        return True


    
            


        


