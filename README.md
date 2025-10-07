# 🏪 Grocery Store Management System

A comprehensive command-line interface grocery store management system built with Python and SQLite. This system provides separate interfaces for **Customers** and **Admins** with role-based access control.

## 📋 Table of Contents

- [Features](#-features)
- [System Requirements](#-system-requirements)
- [Installation & Setup](#-installation--setup)
- [Admin Information](#-admin-information)
- [User Guide](#-user-guide)
- [Database Schema](#-database-schema)
- [Technical Details](#-technical-details)
- [Troubleshooting](#-troubleshooting)
- [Future Enhancements](#-future-enhancements)

## ✨ Features

### 👤 Customer Features
- **User Registration & Login**: Secure customer account management
- **Product Browsing**: View all available grocery products with ratings in beautiful table format
- **Product Search**: Search products by name or category with instant results
- **Shopping Cart**: Add, remove, and manage cart items with quantity control
- **Order Processing**: Place orders with payment options (Cash/Card)
- **Order History**: View past orders and order details
- **Product Reviews**: Rate and review purchased products (1-5 stars)
- **Keep Adding Feature**: Add multiple products without returning to menu

### 👨‍💼 Admin Features
- **Product Management**: Add, update, and manage grocery products
- **Inventory Control**: Update product stock levels in real-time
- **Sales Reports**: View sales statistics and top-selling products
- **Customer Management**: View registered customers and their information
- **Order Management**: Monitor all customer orders with detailed views
- **Store Analytics**: Track revenue and product performance
- **Sample Data**: Add comprehensive grocery catalog for testing

## 🖥️ System Requirements

- **Python**: 3.6 or higher
- **Operating System**: Windows, macOS, or Linux
- **Storage**: Minimal (SQLite database)
- **Dependencies**: None (uses only Python standard library)

## 🚀 Installation & Setup

### 1. Download/Clone the Project
```bash
# If you have the project files, navigate to the directory
cd "path/to/Newroz final project"
```

### 2. Run the System
```bash
python main.py
```

### 3. First Time Setup
When you run the application for the first time:
- The system will automatically create the database and tables
- You'll be prompted to create an admin account
- Sample grocery products will be added automatically
- The system is ready to use!

## 👨‍💼 Admin Information

### Default Admin Account
- **Username**: (Created during first setup)
- **Password**: (Set during first setup)
- **Role**: Admin
- **Permissions**: Full system access

### Admin Dashboard Features

#### 1. 📦 Product Management
- **Add New Product**: Create individual products with name, category, price, and stock
- **View All Products**: See comprehensive product catalog in table format
- **Update Product Stock**: Modify inventory levels for any product
- **Add Sample Products**: Populate store with 50+ grocery items across 10+ categories

#### 2. 📊 Sales Report
- **Total Orders**: Count of all orders placed
- **Total Revenue**: Sum of all sales in BDT
- **Top Selling Products**: Best-performing items by quantity sold
- **Real-time Data**: Always up-to-date statistics

#### 3. 👥 Customer Management
- **Customer List**: View all registered customers
- **Customer Details**: Username, email, and registration information
- **Customer Statistics**: Total customers and their activity

#### 4. 📋 Order Management
- **View All Orders**: Complete order list with customer information
- **Order Details**: Detailed view of individual orders with items and totals
- **Customer Order History**: View all orders for specific customers
- **Order Tracking**: Monitor order status and customer information

### Admin Sample Products
The system includes 50+ sample products across categories:
- **Dairy**: Milk, Eggs, Butter, Cheese, Yogurt
- **Bakery**: Bread, Croissants, Cookies, Cake
- **Grains**: Rice, Flour, Oats, Pasta, Cereal
- **Meat**: Chicken, Beef, Fish, Sausages, Bacon
- **Vegetables**: Tomatoes, Onions, Potatoes, Carrots, Cabbage
- **Fruits**: Bananas, Apples, Oranges, Grapes, Mangoes
- **Beverages**: Juices, Coffee, Tea, Soft Drinks
- **Snacks**: Chips, Chocolate, Nuts, Candy
- **Spices**: Salt, Sugar, Pepper, Garlic, Ginger
- **Frozen**: Pizza, Frozen Vegetables, Ice Cream
- **Personal Care**: Shampoo, Soap, Toothpaste, Vitamins

## 👤 User Guide

### Customer Experience

#### 1. Registration & Login
```
🏪 Welcome to Grocery Store Management System
==================================================
1. 👤 Customer Sign Up
2. 👤 Customer Login
3. 👨‍💼 Admin Login
4. 🚪 Exit
```

#### 2. Customer Dashboard
```
🛒 Customer Dashboard - Welcome [username]!
==================================================
1. 🛍️  Browse All Products
2. 🔍 Search Products
3. 🛒 View My Cart
4. 📦 My Orders
5. ⭐ Review Products
6. 👋 Logout
```

#### 3. Product Browsing
- **Beautiful Table View**: Professional product display with categories, prices, and ratings
- **Category Summary**: See available categories and item counts
- **Keep Adding**: Add multiple products without returning to menu
- **Stock Information**: Real-time availability display

#### 4. Shopping Cart
```
🛒 Cart Options
------------------------------
1. Add More Items
2. Reduce Item Quantity
3. Remove Item Completely
4. Clear Entire Cart
5. Proceed to Checkout
6. Back to Dashboard
```

#### 5. Order Process
- **Cart Review**: See all items and total amount
- **Payment Options**: Cash on Delivery or Card Payment
- **Order Confirmation**: Receive order ID and status
- **Automatic Stock Update**: Inventory adjusted automatically

### Admin Experience

#### 1. Admin Login
- Use admin credentials created during setup
- Access full administrative dashboard

#### 2. Admin Dashboard
```
👨‍💼 Admin Dashboard - Welcome [admin]!
==================================================
1. 📦 Manage Products
2. 📊 View Sales Report
3. 👥 Manage Customers
4. 📋 View All Orders
5. 👋 Logout
```

#### 3. Product Management
```
📦 Product Management
------------------------------
1. Add New Product
2. View All Products
3. Update Product Stock
4. Add Sample Products
5. Back to Admin Dashboard
```

#### 4. Order Management
```
📋 All Orders
--------------------
[Order List with Customer Info]

Options:
1. Refresh Order List
2. View Order Details
3. View Customer Order History
4. Back to Admin Dashboard
```

## 🗄️ Database Schema

The system uses SQLite with the following tables:

### Users Table
```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    address TEXT,
    role TEXT DEFAULT 'customer'
)
```

### Products Table
```sql
CREATE TABLE products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    category TEXT,
    price REAL NOT NULL,
    stock INTEGER NOT NULL
)
```

### Carts Table
```sql
CREATE TABLE carts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    product_id INTEGER,
    quantity INTEGER,
    FOREIGN KEY(user_id) REFERENCES users(id),
    FOREIGN KEY(product_id) REFERENCES products(id)
)
```

### Orders Table
```sql
CREATE TABLE orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    total_amount REAL,
    status TEXT,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(user_id) REFERENCES users(id)
)
```

### Order Items Table
```sql
CREATE TABLE order_items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    order_id INTEGER,
    product_id INTEGER,
    quantity INTEGER,
    price REAL,
    FOREIGN KEY(order_id) REFERENCES orders(id),
    FOREIGN KEY(product_id) REFERENCES products(id)
)
```

### Reviews Table
```sql
CREATE TABLE reviews (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    product_id INTEGER,
    rating INTEGER,
    comment TEXT,
    created_at TEXT,
    FOREIGN KEY(user_id) REFERENCES users(id),
    FOREIGN KEY(product_id) REFERENCES products(id)
)
```

### ✅ What the System Can Do:
- **Complete Grocery Store Management**: Full-featured store operations
- **Customer Shopping Experience**: Professional shopping interface
- **Admin Store Management**: Comprehensive administrative tools
- **Real-Time Inventory**: Live stock tracking and updates
- **Order Processing**: Complete order lifecycle management
- **Customer Reviews**: Product rating and feedback system
- **Sales Analytics**: Business performance tracking
- **Data Management**: Secure and reliable data storage
- **Role-Based Security**: Proper access control
- **Professional Interface**: Clean, user-friendly design

---

**🎉 Enjoy managing your Grocery Store with this comprehensive CLI system! 🛒🏪**

