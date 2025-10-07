from db import get_connection
from models.product import Product

class Cart:
    def __init__(self, user_id):
        self.user_id = user_id

    def add_item(self, product_id, quantity):
        """Add a product to the cart (update quantity if exists)"""
        conn = get_connection()
        cur = conn.cursor()

        # Check if product exists
        product = Product.get_by_id(product_id)
        if not product:
            print("❌ Product not found.")
            conn.close()
            return

        # Check stock availability
        if quantity > product.stock:
            print(f"⚠️ Only {product.stock} items available in stock.")
            conn.close()
            return

        # Check if already in cart
        cur.execute("SELECT * FROM carts WHERE user_id=? AND product_id=?", (self.user_id, product_id))
        row = cur.fetchone()

        if row:
            new_qty = row['quantity'] + quantity
            if new_qty > product.stock:
                print(f"⚠️ You can't add more than {product.stock} in total.")
                conn.close()
                return
            cur.execute("UPDATE carts SET quantity=? WHERE id=?", (new_qty, row['id']))
        else:
            cur.execute("INSERT INTO carts (user_id, product_id, quantity) VALUES (?, ?, ?)",
                        (self.user_id, product_id, quantity))

        conn.commit()
        conn.close()
        print(f"✅ Added {quantity} x '{product.name}' to your cart.")

    def view_cart(self):
        """Display the user's cart"""
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            SELECT c.id AS cart_id, p.id AS product_id, p.name, p.price, c.quantity
            FROM carts c
            JOIN products p ON c.product_id = p.id
            WHERE c.user_id=?
        """, (self.user_id,))
        rows = cur.fetchall()
        conn.close()

        if not rows:
            print("\n🛒 Your cart is empty.")
            return

        print("\n🛍️ Your Cart:")
        total = 0
        for row in rows:
            line_total = row['price'] * row['quantity']
            total += line_total
            print(f"[{row['cart_id']}] {row['name']} - {row['quantity']} x {row['price']} BDT = {line_total} BDT")
        print(f"\n💰 Total: {total} BDT")

    def remove_item(self, cart_id):
        """Remove an item from the cart using cart_id"""
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("DELETE FROM carts WHERE id=? AND user_id=?", (cart_id, self.user_id))
        if cur.rowcount > 0:
            print("🗑️ Item removed from cart.")
        else:
            print("❌ No item found with that ID in your cart.")
        conn.commit()
        conn.close()

    def clear_cart(self):
        """Clear the entire cart for the user"""
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("DELETE FROM carts WHERE user_id=?", (self.user_id,))
        conn.commit()
        conn.close()
        print("🧹 Cart cleared.")

    def get_items_for_order(self):
        """Get cart items formatted for order creation"""
        conn = get_connection()
        cur = conn.cursor()
        cur.execute('''SELECT c.product_id, c.quantity, p.price
                     FROM carts c
                     JOIN products p ON c.product_id = p.id
                     WHERE c.user_id = ?''', (self.user_id,))
        rows = cur.fetchall()
        conn.close()
        return [{"product_id": row['product_id'], "quantity": row['quantity'], "price": row['price']} for row in rows]

    def get_total_price(self):
        """Calculate total price of items in cart"""
        conn = get_connection()
        cur = conn.cursor()
        cur.execute('''SELECT SUM(c.quantity * p.price) as total
                     FROM carts c
                     JOIN products p ON c.product_id = p.id
                     WHERE c.user_id = ?''', (self.user_id,))
        result = cur.fetchone()
        conn.close()
        return result['total'] if result['total'] else 0

    def update_item_quantity(self, cart_id, new_quantity):
        """Update the quantity of a specific cart item"""
        conn = get_connection()
        cur = conn.cursor()
        
        # Verify the cart item belongs to this user
        cur.execute("SELECT * FROM carts WHERE id = ? AND user_id = ?", (cart_id, self.user_id))
        item = cur.fetchone()
        
        if not item:
            print("❌ Cart item not found.")
            conn.close()
            return False
        
        # Check if new quantity is valid
        if new_quantity <= 0:
            print("❌ Quantity must be greater than 0.")
            conn.close()
            return False
        
        # Check stock availability
        product = Product.get_by_id(item['product_id'])
        if new_quantity > product.stock:
            print(f"⚠️ Only {product.stock} items available in stock.")
            conn.close()
            return False
        
        # Update the quantity
        cur.execute("UPDATE carts SET quantity = ? WHERE id = ?", (new_quantity, cart_id))
        conn.commit()
        conn.close()
        
        print(f"✅ Updated quantity to {new_quantity}")
        return True
