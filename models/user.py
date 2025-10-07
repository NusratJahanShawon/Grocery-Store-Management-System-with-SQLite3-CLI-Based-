from db import get_connection
import hashlib

class User:
    def __init__(self, id, username, email, address, role="customer"):
        self.id = id
        self.username = username
        self.email = email
        self.address = address
        self.role = role

    @staticmethod
    def hash_password(password):
        return hashlib.sha256(password.encode()).hexdigest()

    @classmethod
    def signup(cls, username, password, email, role="customer"):
        conn = get_connection()
        cur = conn.cursor()
        hashed = cls.hash_password(password)
        try:
            cur.execute("INSERT INTO users (username, password, email, role) VALUES (?, ?, ?, ?)",
                        (username, hashed, email, role))
            conn.commit()
            print("✅ Signup successful.")
        except Exception as e:
            print("❌ Signup failed:", e)
        finally:
            conn.close()

    @classmethod
    def login(cls, username, password):
        conn = get_connection()
        cur = conn.cursor()
        hashed = cls.hash_password(password)
        cur.execute("SELECT * FROM users WHERE username=? AND password=?", (username, hashed))
        row = cur.fetchone()
        conn.close()

        if row:
            # Handle both old and new database structures
            try:
                role = row['role'] if row['role'] is not None else 'customer'
            except (KeyError, IndexError):
                role = 'customer'
            
            print(f"👋 Welcome back, {row['username']}! ({role.title()})")
            return cls(row['id'], row['username'], row['email'], row['address'], role)
        else:
            print("❌ Invalid username or password.")
            return None
