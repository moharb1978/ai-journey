from shop.models import Item
from shop.store import Inventory
import logging
import os
from dotenv import load_dotenv


load_dotenv()

app_name = os.getenv("APP_NAME", "Shop")
log_level = os.getenv("LOG_LEVEL", "INFO")

logging.basicConfig(
    level=log_level,
    format="%(asctime)s [%(levelname)s] %(message)s",)

logging.info("Starting %s", app_name)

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