from shop.models import Item

import logging

logger = logging.getLogger(__name__)


class Inventory:
    def __init__(self): 
        self.items = []

    def add_item(self, item: Item) -> None:
        self.items.append(item)
        logger.info("Added item: %s", item.name)
        
    def total_value(self) -> float:
        logger.debug("Computing total for %d items", len(self.items))
        total = 0
        for item in self.items:
            total = total + item.total()
        return total

    def find(self, name: str) -> Item | None:
        for item in self.items:
            if item.name == name:
                return item
        logger.warning("Item not found: %s", name)
        return None