import logging
import os

from dotenv import load_dotenv

from shop.errors import ItemNotFoundError
from shop.models import Item
from shop.store import load_inventory

load_dotenv()

app_name = os.getenv("APP_NAME", "Shop")
log_level = os.getenv("LOG_LEVEL", "INFO")
data_file = os.getenv("DATA_FILE", "inventory.json")

logging.basicConfig(
    level=log_level,
    format="%(asctime)s [%(levelname)s] %(message)s",
)

logging.info("Starting %s", app_name)

inv = load_inventory(data_file)

if not inv.items:
    inv.add_item(Item("Laptop", 1500, 2))
    inv.add_item(Item("Mouse", 25, 10))
    inv.add_item(Item("Pen", 5, 500))

print("Total value:", inv.total_value())

try:
    inv.remove_item("Chair")
except ItemNotFoundError as e:
    logging.error("%s", e)

inv.save(data_file)