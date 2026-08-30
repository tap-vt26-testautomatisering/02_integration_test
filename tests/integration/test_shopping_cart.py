import pytest

from src.shop.inventory import Inventory
from src.shop.shoppingcart import ShoppingCart
from src.shop.items import InventoryItem


@pytest.mark.integration
def test_add_item_to_cart__item_exists_in_inventory():
    """Test: Kan lägga till produkt som finns på lager"""
    # Setup
    inventory = Inventory()
    inventory.add_item(InventoryItem(1, "Laptop", 999, 5))
    cart = ShoppingCart(inventory)

    # Action
    result = cart.add_item(1, 3)

    # Assert
    assert result is True
    assert len(cart.cart_items) == 1
    assert cart.cart_items[0].amount_in_cart == 3
    assert inventory.get_stock(1) == 2  # 5 - 3 = 2 kvar


@pytest.mark.integration
def test_add_item_to_cart__item_not_enough_in_inventory():
    """Test: Kan INTE lägga till mer än vad finns på lager"""
    # Setup
    inventory = Inventory()
    inventory.add_item(InventoryItem(1, "Laptop", 999, 5))
    cart = ShoppingCart(inventory)

    # Action
    result = cart.add_item(1, 10)  # Vill köpa 10 men bara 5 finns

    # Assert
    assert result is False
    assert len(cart.cart_items) == 0  # Ingenting lades till
    assert inventory.get_stock(1) == 5  # Lagret är opåverkat
