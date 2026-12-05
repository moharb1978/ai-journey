#class Item:
 #   def __init__(self, name, price, quantity):
  #      self.name = name
   #     self.price = price
    #    self.quantity = quantity

    #def total(self):
     #   return self.price * self.quantity

from dataclasses import dataclass


@dataclass
class Item:
    name: str
    price: float
    quantity: int

    def total(self):
        return self.price * self.quantity
    
    def is_expensive(self):
        return self.price > 1000

class Inventory:
    def __init__(self):
        self.items = []

    def add_item(self, item):
        self.items.append(item)

    def total_value(self):
        total = 0
        for item in self.items:
            total = total + item.total()
        return total

    def find(self, name):
        for item in self.items:
            if self.items == name:
                return item
        return None         
        
laptop = Item("Laptop", 1500, 2)
mouse = Item("Mouse", 25, 10)
pen = Item("Pen", 5, 500)

print(laptop.name)
print(laptop.total())
print(mouse.total())
print(laptop)

if laptop.is_expensive():
    print("expensive!")

if mouse.is_expensive():
    print("expensive!")

if pen.is_expensive():
    print("expensive!")

inv = Inventory()
inv.add_item(laptop)
inv.add_item(mouse)
inv.add_item(pen)

print(inv.total_value())
print(inv.find("Mouse"))
print(inv.find("Chair"))