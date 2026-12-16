from db import get_connection


with get_connection() as conn:
    with conn.cursor() as cur:
        cur.execute("""
            CREATE TABLE IF NOT EXISTS orders (
                order_id INTEGER PRIMARY KEY,
                customer TEXT NOT NULL,
                city TEXT NOT NULL,
                product TEXT NOT NULL,
                quantity INTEGER NOT NULL,
                price NUMERIC(10, 2) NOT NULL
            )
        """)
        cur.execute(
            "INSERT INTO orders (order_id, customer, city, product, quantity, price) "
            "VALUES (%s, %s, %s, %s, %s, %s) ON CONFLICT (order_id) DO NOTHING",
            (1, "Ahmed", "Riyadh", "Laptop", 1, 1500),
        )

with get_connection() as conn:
    with conn.cursor() as cur:
        cur.execute("SELECT * FROM orders")
        for row in cur.fetchall():
            print(row)    