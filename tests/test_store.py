from shop.models import Item
from shop.store import Inventory


def make_inventory():
    inv = Inventory()
    inv.add_item(Item("Laptop", 1500, 2))
    inv.add_item(Item("Mouse", 25, 10))
    inv.add_item(Item("Pen", 5, 500))
    return inv


def test_total_value():
    inv = make_inventory()
    assert inv.total_value() == 5750


def test_find_existing():
    inv = make_inventory()
    item = inv.find("Mouse")
    assert item is not None
    assert item.price == 25


def test_find_missing():
    inv = make_inventory()
    assert inv.find("Chair") is None

    