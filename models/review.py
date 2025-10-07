# models/review.py
from db import get_connection
from datetime import datetime

class Review:
    def __init__(self, user_id, product_id, rating, comment, created_at):
        self.user_id = user_id
        self.product_id = product_id
        self.rating = rating
        self.comment = comment
        self.created_at = created_at

    @staticmethod
    def add_review(user_id, product_id, rating, comment=""):
        conn = get_connection()
        cur = conn.cursor()
        created = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        # Check if the user already reviewed this product
        cur.execute("SELECT id FROM reviews WHERE user_id = ? AND product_id = ?", (user_id, product_id))
        exists = cur.fetchone()
        if exists:
            cur.execute("UPDATE reviews SET rating = ?, comment = ?, created_at = ? WHERE id = ?",
                      (rating, comment, created, exists['id']))
            print("✍️ Review updated successfully.")
        else:
            cur.execute("INSERT INTO reviews (user_id, product_id, rating, comment, created_at) VALUES (?, ?, ?, ?, ?)",
                      (user_id, product_id, rating, comment, created))
            print("✅ Review added successfully.")
        conn.commit()
        conn.close()

    @staticmethod
    def get_reviews_for_product(product_id):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute('''SELECT r.rating, r.comment, u.username, r.created_at
                     FROM reviews r
                     JOIN users u ON r.user_id = u.id
                     WHERE r.product_id = ?''', (product_id,))
        rows = cur.fetchall()
        conn.close()
        return rows

    @staticmethod
    def get_average_rating(product_id):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT AVG(rating) FROM reviews WHERE product_id = ?", (product_id,))
        avg = cur.fetchone()[0]
        conn.close()
        return round(avg, 1) if avg else None
