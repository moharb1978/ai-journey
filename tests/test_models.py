from shop.models import Item

def test_total():
    item = Item("Laptop", 1500, 2)
    assert item.total() == 3000


def test_is_expensive_true():
    assert Item("Laptop", 1500, 2).is_expensive() is True

def test_is_expensive_false():
    assert Item("Pen", 5, 500).is_expensive() is False

