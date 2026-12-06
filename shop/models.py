from dataclasses import dataclass


@dataclass
class Item:
    name: str
    price: float
    quantity: int

    def total(self) -> float:
        return self.price * self.quantity
    
    def is_expensive(self) -> bool:
        return self.price > 1000