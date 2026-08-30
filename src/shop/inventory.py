from .items import InventoryItem, CartItem

class Inventory:
    def __init__(self):
        self.items = {}

    def get_stock(self, item_id):
        """Returnerar lagermängd för en produkt"""
        return self.items[item_id].amount_in_stock

    def add_item(self, inventory_item):
        """Lägg till produkt på lagret"""
        self.items[inventory_item.id] = inventory_item

    def remove_from_stock(self, item_id, amount):
        """Ta bort produkt från lagret"""
        if self.items[item_id].amount_in_stock >= amount:
            self.items[item_id].amount_in_stock -= amount
            return True
        else:
            return False
        
    