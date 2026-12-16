from db import get_connection
import pandas as pd

dataf = pd.read_csv("orders.csv")

rows = dataf.to_dict("records")


with get_connection() as conn:
    with conn.cursor() as cur:
       for row in rows: 
        cur.execute(
            "INSERT INTO orders (order_id, customer, city, product, quantity, price) "
            "VALUES (%s, %s, %s, %s, %s, %s) ON CONFLICT (order_id) DO NOTHING",
            (row["order_id"], row["customer"], row["city"], row["product"],row["quantity"],row["price"])
        )
with get_connection() as conn:
    with conn.cursor() as cur:
        cur.execute("SELECT city, SUM(quantity * price) FROM orders GROUP BY city ORDER BY 2 DESC")
        for row in cur.fetchall():
            print(row)  
