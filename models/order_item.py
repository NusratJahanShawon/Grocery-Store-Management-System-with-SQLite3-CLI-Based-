# models/order_item.py
from db import get_connection

class OrderItem:
    def __init__(self, order_id, product_id, quantity, price):
        self.order_id = order_id
        self.product_id = product_id
        self.quantity = quantity
        self.price = price

    @staticmethod
    def add_items(order_id, items):
        conn = get_connection()
        cur = conn.cursor()
        for item in items:
            cur.execute("INSERT INTO order_items (order_id, product_id, quantity, price) VALUES (?, ?, ?, ?)",
                      (order_id, item['product_id'], item['quantity'], item['price']))
        conn.commit()
        conn.close()

    @staticmethod
    def get_items_by_order(order_id):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute('''SELECT oi.product_id, p.name, oi.quantity, oi.price
                     FROM order_items oi
                     JOIN products p ON oi.product_id = p.id
                     WHERE oi.order_id = ?''', (order_id,))
        rows = cur.fetchall()
        conn.close()
        return rows
