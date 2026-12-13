from dataclasses import dataclass
from shop.errors import InvalidItemError

@dataclass
class Item:
    name: str
    price: float
    quantity: int

    def total(self) -> float:
        return self.price * self.quantity
    
    def is_expensive(self) -> bool:
        return self.price > 1000

    def __post_init__(self) -> None:
        if self.price < 0:
            raise InvalidItemError(f"Price cannot be negative: {self.price}")
        if self.quantity < 0:
            raise InvalidItemError(f"Quantity cannot be negative: {self.quantity}")
        