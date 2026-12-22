from etl.extract import read_rows
from etl.load import load_orders
from etl.transform import validate_rows

rows = read_rows("new_orders.csv")
valid, rejected = validate_rows(rows)
print(len(valid), len(rejected))
print("New rows:", load_orders(valid))