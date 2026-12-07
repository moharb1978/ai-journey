from shop.models import Item
from shop.store import Inventory


laptop = Item("Laptop", 1500, 2)
mouse = Item("Mouse", 25, 10)
pen = Item("Pen", 5, 500)

inv = Inventory()
inv.add_item(laptop)
inv.add_item(mouse)
inv.add_item(pen)

print(inv.total_value())
print(inv.find("Mouse"))
print(inv.find("Chair"))