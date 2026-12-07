from shop.models import Item


class Inventory:
    def __init__(self): 
        self.items = []

    def add_item(self, item: Item) -> None:
        self.items.append(item)

    def total_value(self) -> float:
        total = 0
        for item in self.items:
            total = total + item.total()
        return total

    def find(self, name: str) -> Item | None:
        for item in self.items:
            if item.name == name:
                return item
        return None