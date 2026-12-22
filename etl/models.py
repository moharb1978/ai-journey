from pydantic import BaseModel, Field


class Order(BaseModel):
    order_id: int
    customer: str = Field(min_length=1)
    city: str
    product: str
    quantity: int = Field(gt=0)
    price: float = Field(gt=0)

    def total(self) -> float:
        return self.quantity * self.price