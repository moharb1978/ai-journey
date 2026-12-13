import pytest

import json

from dataclasses import asdict

from shop.errors import ItemNotFoundError

from shop.models import Item

from shop.errors import InvalidItemError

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

    def remove_item(self, name: str) -> None:
        item = self.find(name)
        if item is None:
            raise ItemNotFoundError(f"Item not found: {name}")
        self.items.remove(item)
        logger.info("Removed item: %s", name)

    def save(self, path: str) -> None:
        data = []
        for item in self.items:
            data.append(asdict(item))
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
        logger.info("Saved %d items to %s", len(self.items), path)

def load_inventory(path: str) -> Inventory:
    inv = Inventory()
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        logger.warning("File not found: %s, starting empty", path)
        return inv
    for row in data:
        inv.add_item(Item(**row))
    return inv        