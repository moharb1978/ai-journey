import pytest

from shop.errors import InvalidItemError

from shop.models import Item

def test_total():
    item = Item("Laptop", 1500, 2)
    assert item.total() == 3000

def test_is_expensive_true():
    assert Item("Laptop", 1500, 2).is_expensive() is True

def test_is_expensive_false():
    assert Item("Pen", 5, 500).is_expensive() is False

def test_negative_price_raises():
    with pytest.raises(InvalidItemError):
        Item("Bad", -5, 1)

def test_negative_quantity_raises():
    with pytest.raises(InvalidItemError):
        Item("Bad", 3, -2)
