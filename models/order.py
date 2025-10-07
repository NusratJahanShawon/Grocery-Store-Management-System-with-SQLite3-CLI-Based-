# models/order.py
from db import get_connection
from models.product import Product

class Order:
    def __init__(self, id, user_id, total_amount, status, created_at):
        self.id = id
        self.user_id = user_id
        self.total_amount = total_amount
        self.status = status
        self.created_at = created_at

    @classmethod
    def place_order(cls, user_id):
        """Create an order from the user's cart"""
        conn = get_connection()
        cur = conn.cursor()

        # 1. Fetch all cart items
        cur.execute("""
            SELECT c.id AS cart_id, p.id AS product_id, p.name, p.price, p.stock, c.quantity
            FROM carts c
            JOIN products p ON c.product_id = p.id
            WHERE c.user_id=?
        """, (user_id,))
        cart_items = cur.fetchall()

        if not cart_items:
            print("🛒 Your cart is empty. Add items before checkout.")
            conn.close()
            return None

        # 2. Check stock availability for all items
        for item in cart_items:
            if item['quantity'] > item['stock']:
                print(f"❌ Not enough stock for '{item['name']}'. Available: {item['stock']}")
                conn.close()
                return None

        # 3. Calculate total
        total = sum(item['price'] * item['quantity'] for item in cart_items)

        # 4. Payment simulation
        print(f"\n💰 Total Amount: {total} BDT")
        print("Select Payment Method:")
        print("1. Cash on Delivery")
        print("2. Card (Simulated)")
        pay_choice = input("Enter choice: ")

        if pay_choice not in ["1", "2"]:
            print("❌ Invalid payment method.")
            conn.close()
            return None

        payment_method = "Cash on Delivery" if pay_choice == "1" else "Card"

        # 5. Create order
        cur.execute("""
            INSERT INTO orders (user_id, total_amount, status)
            VALUES (?, ?, ?)
        """, (user_id, total, f"Placed ({payment_method})"))
        order_id = cur.lastrowid

        # 6. Insert order_items and update product stock
        for item in cart_items:
            cur.execute("""
                INSERT INTO order_items (order_id, product_id, quantity, price)
                VALUES (?, ?, ?, ?)
            """, (order_id, item['product_id'], item['quantity'], item['price']))

            # Deduct stock
            new_stock = item['stock'] - item['quantity']
            cur.execute("UPDATE products SET stock=? WHERE id=?", (new_stock, item['product_id']))

        # 7. Clear cart
        cur.execute("DELETE FROM carts WHERE user_id=?", (user_id,))

        conn.commit()
        conn.close()

        print("\n✅ Order placed successfully!")
        print(f"🧾 Order ID: {order_id}")
        print(f"📦 Status: Placed ({payment_method})")
        print(f"💵 Total Paid: {total} BDT")

        return order_id

    @classmethod
    def get_user_orders(cls, user_id):
        """Fetch all orders for a user"""
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            SELECT * FROM orders
            WHERE user_id=?
            ORDER BY created_at DESC
        """, (user_id,))
        rows = cur.fetchall()
        conn.close()

        orders = [cls(row['id'], row['user_id'], row['total_amount'], row['status'], row['created_at']) for row in rows]
        return orders

    @classmethod
    def view_order_details(cls, order_id):
        """View products inside a specific order"""
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            SELECT p.name, oi.quantity, oi.price
            FROM order_items oi
            JOIN products p ON oi.product_id = p.id
            WHERE oi.order_id=?
        """, (order_id,))
        items = cur.fetchall()
        conn.close()

        if not items:
            print("❌ No items found for this order.")
            return

        print(f"\n🧾 Order #{order_id} Details:")
        total = 0
        for item in items:
            line_total = item['quantity'] * item['price']
            total += line_total
            print(f"- {item['name']} x {item['quantity']} = {line_total} BDT")
        print(f"💰 Total: {total} BDT")

    @classmethod
    def create_order(cls, user_id, total_amount):
        """Create a new order"""
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO orders (user_id, total_amount, status)
            VALUES (?, ?, ?)
        """, (user_id, total_amount, "Pending"))
        order_id = cur.lastrowid
        conn.commit()
        conn.close()
        return order_id

    @classmethod
    def list_user_orders(cls, user_id):
        """List all orders for a user"""
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            SELECT id, user_id, total_amount, status, created_at
            FROM orders
            WHERE user_id=?
            ORDER BY created_at DESC
        """, (user_id,))
        rows = cur.fetchall()
        conn.close()
        return rows