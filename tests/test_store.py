import pytest

from shop.store import Inventory, load_inventory

from shop.models import Item
from shop.store import Inventory
from shop.errors import ItemNotFoundError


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


def test_remove_existing():
    inv = make_inventory()
    inv.remove_item("Mouse")
    assert inv.find("Mouse") is None
    assert inv.total_value() == 5500


def test_remove_missing_raises():
    inv = make_inventory()
    with pytest.raises(ItemNotFoundError):
        inv.remove_item("Chair")    


def test_save_and_load(tmp_path):
    path = tmp_path / "inv.json"
    inv = make_inventory()
    inv.save(str(path))
    loaded = load_inventory(str(path))
    assert loaded.total_value() == 5750
    assert loaded.find("Mouse") is not None


def test_load_missing_file_returns_empty(tmp_path):
    path = tmp_path / "nothing.json"
    loaded = load_inventory(str(path))
    assert loaded.items == []