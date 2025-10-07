from db import get_connection
from models.review import Review

class Product:
    def __init__(self, id, name, category, price, stock):
        self.id = id
        self.name = name
        self.category = category
        self.price = price
        self.stock = stock

    @classmethod
    def add_product(cls, name, category, price, stock):
        """Admin: Add a new product to the database"""
        conn = get_connection()
        cur = conn.cursor()
        try:
            cur.execute(
                "INSERT INTO products (name, category, price, stock) VALUES (?, ?, ?, ?)",
                (name, category, price, stock)
            )
            conn.commit()
            print(f"✅ Product '{name}' added successfully.")
        except Exception as e:
            print("❌ Failed to add product:", e)
        finally:
            conn.close()

    @classmethod
    def get_all(cls):
        """Fetch all products from the database"""
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM products")
        rows = cur.fetchall()
        conn.close()

        products = [cls(row['id'], row['name'], row['category'], row['price'], row['stock']) for row in rows]
        return products

    @classmethod
    def search(cls, keyword):
        """Search products by name or category"""
        conn = get_connection()
        cur = conn.cursor()
        pattern = f"%{keyword}%"
        cur.execute("SELECT * FROM products WHERE name LIKE ? OR category LIKE ?", (pattern, pattern))
        rows = cur.fetchall()
        conn.close()

        products = [cls(row['id'], row['name'], row['category'], row['price'], row['stock']) for row in rows]
        return products

    @classmethod
    def get_by_id(cls, product_id):
        """Fetch a single product by ID"""
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM products WHERE id=?", (product_id,))
        row = cur.fetchone()
        conn.close()

        if row:
            return cls(row['id'], row['name'], row['category'], row['price'], row['stock'])
        else:
            return None

    def display(self):
        """Pretty print the product info"""
        avg_rating = Review.get_average_rating(self.id)
        rating_str = f"⭐ {avg_rating}/5" if avg_rating else "No ratings yet"
        print(f"[{self.id}] {self.name} ({self.category}) - {self.price} BDT | Stock: {self.stock} | {rating_str}")
    
    def display_table_row(self, index):
        """Display product in table format"""
        avg_rating = Review.get_average_rating(self.id)
        rating_str = f"{avg_rating}/5" if avg_rating else "N/A"
        return f"{index:2d} | {self.id:3d} | {self.name[:25]:<25} | {self.category[:12]:<12} | {self.price:8.1f} BDT | {self.stock:5d} | {rating_str:>6}"