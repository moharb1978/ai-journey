import csv

from pydantic import BaseModel, Field, ValidationError

# ضع تعريف الصنف Order هنا
class Order(BaseModel):
    order_id: int
    customer: str = Field(min_length=1)
    city: str
    product: str
    quantity: int = Field(gt=0)
    price: float = Field(gt=0)
    
    def total(self) -> float:
        return self.quantity * self.price

with open("bad_orders.csv", newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))


    valid_orders = []
    invalid_count = 0

    for row in rows:
      try:
          order = Order.model_validate(row)
          valid_orders.append(order)
      except ValidationError as e:
        invalid_count += 1
        print("Rejected order", row["order_id"])
        for err in e.errors():
            print("  ", err["loc"], err["msg"])

print("Valid:", len(valid_orders))
print("Invalid:", invalid_count)
print("Total:", sum(o.total() for o in valid_orders))