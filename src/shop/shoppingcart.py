from .items import InventoryItem, CartItem


class ShoppingCart:
    def __init__(self, inventory):
        self.inventory = inventory
        self.cart_items = []

    def add_item(self, product_id, amount):
        """Lägg till produkt i kundvagnen - returnera True om lyckat, False om inte"""
        # Kontrollera om det finns på lager
        if self.inventory.get_stock(product_id) >= amount:
            # Hämta produktinfo från inventory
            item = self.inventory.items[product_id]
            # Skapa CartItem
            cart_item = CartItem(product_id, item.name, item.price, amount)
            # Lägg i vagnen
            self.cart_items.append(cart_item)
            # Minska lagret
            self.inventory.remove_from_stock(product_id, amount)
            return True
        else:
            return False