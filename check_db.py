from db import get_connection

with get_connection() as conn:
    with conn.cursor() as cur:
        cur.execute("SELECT order_id, customer FROM orders WHERE order_id > 10")
        print(cur.fetchall())