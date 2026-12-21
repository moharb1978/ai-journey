from pydantic import BaseModel, Field
from pydantic import ValidationError

class Order(BaseModel):
    order_id: int
    customer: str = Field(min_length=1)
    city: str
    product: str
    quantity: int = Field(gt=0)
    price: float = Field(gt=0)

    def total(self) -> float:
        return self.quantity * self.price


order = Order(
    order_id=1,
    customer="Ahmed",
    city="Riyadh",
    product="Laptop",
    quantity=1,
    price=1500,
)
print(order)
print(order.total())

order2 = Order(
    order_id="2",
    customer="Sara",
    city="Jeddah",
    product="Mouse",
    quantity="3",
    price="25",
)
print(order2)
print(type(order2.quantity))


try:
    Order(order_id=3, customer="Ali", city="Riyadh", product="Pen",
          quantity=5, price=5)
except ValidationError as e:
    print(e.error_count(), "errors")
    for err in e.errors():
        print(err["loc"], err["msg"])

row = {"order_id": "4", "customer": "Khaled", "city": "Dammam",
       "product": "Laptop", "quantity": "2", "price": "1500"}

order = Order.model_validate(row)
print(order)
print(order.model_dump())        