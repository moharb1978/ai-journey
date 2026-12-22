from db import get_connection
from etl.models import Order


def load_orders(orders: list[Order]) -> int:
    inserted = 0
    # 1. افتح الاتصال والمؤشر (كتلتا with)
    with get_connection() as conn:
        with conn.cursor() as cur:
            for order in orders:
                cur.execute(
                    "INSERT INTO orders (order_id, customer, city, product, quantity, price) "
                    "VALUES (%s, %s, %s, %s, %s, %s) ON CONFLICT (order_id) DO NOTHING",
                    (order.order_id, order.customer, order.city,order.product,order.quantity,order.price),
                )
        row_check = cur.rowcount
        if row_check == 1:
           inserted = inserted + 1

    return  inserted
   
    # 2. لكل طلب: نفّذ INSERT ... ON CONFLICT (order_id) DO NOTHING
    # 3. إن أُدخل الصف فعلاً، زد inserted بواحد
    inserted = inserted + 1
    # 4. أعد inserted (خارج with)