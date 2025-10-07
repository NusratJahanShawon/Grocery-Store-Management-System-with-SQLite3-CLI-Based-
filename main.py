from models.user import User
from db import init_db
from models.product import Product
from models.cart import Cart
from models.order import Order
from models.order_item import OrderItem
from models.review import Review


def main_menu():
    print("\n🏪 Welcome to Grocery Store Management System")
    print("=" * 50)
    print("1. 👤 Customer Sign Up")
    print("2. 👤 Customer Login")
    print("3. 👨‍💼 Admin Login")
    print("4. 🚪 Exit")
    print("=" * 50)


def customer_signup():
    print("\n📝 Customer Registration")
    print("-" * 30)
    username = input("Username: ")
    password = input("Password: ")
    email = input("Email: ")
    address = input("Address (optional): ")
    
    User.signup(username, password, email, "customer")
    print("✅ Customer account created successfully!")


def admin_login():
    print("\n👨‍💼 Admin Login")
    print("-" * 20)
    username = input("Admin Username: ")
    password = input("Admin Password: ")
    
    user = User.login(username, password)
    if user and user.role == "admin":
        admin_dashboard(user)
    elif user and user.role != "admin":
        print("❌ Access denied. This account is not an admin.")
    else:
        print("❌ Invalid admin credentials.")


def customer_login():
    print("\n👤 Customer Login")
    print("-" * 20)
    username = input("Username: ")
    password = input("Password: ")
    
    user = User.login(username, password)
    if user and user.role == "customer":
        customer_dashboard(user)
    elif user and user.role != "customer":
        print("❌ This is an admin account. Please use admin login.")
    else:
        print("❌ Invalid customer credentials.")


def customer_dashboard(user):
    cart = Cart(user.id)

    while True:
        print(f"\n🛒 Customer Dashboard - Welcome {user.username}!")
        print("=" * 50)
        print("1. 🛍️  Browse All Products")
        print("2. 🔍 Search Products")
        print("3. 🛒 View My Cart")
        print("4. 📦 My Orders")
        print("5. ⭐ Review Products")
        print("6. 👋 Logout")
        print("=" * 50)
        
        choice = input("Choose an option (1-6): ")

        if choice == "1":
            browse_products(cart)
        elif choice == "2":
            search_products(cart)
        elif choice == "3":
            cart_menu(cart)
        elif choice == "4":
            view_orders(user.id)
        elif choice == "5":
            review_products(user.id)
        elif choice == "6": 
            print("👋 Logged out successfully!")
            break
        else:
            print("❌ Invalid choice. Please try again.")


def admin_dashboard(user):
    while True:
        print(f"\n👨‍💼 Admin Dashboard - Welcome {user.username}!")
        print("=" * 50)
        print("1. 📦 Manage Products")
        print("2. 📊 View Sales Report")
        print("3. 👥 Manage Customers")
        print("4. 📋 View All Orders")
        print("5. 👋 Logout")
        print("=" * 50)
        
        choice = input("Choose an option (1-5): ")
        
        if choice == "1":
            manage_products()
        elif choice == "2":
            view_sales_report()
        elif choice == "3":
            manage_customers()
        elif choice == "4":
            view_all_orders()
        elif choice == "5":
            print("👋 Logged out successfully!")
            break
        else:
            print("❌ Invalid choice. Please try again.")


def browse_products(cart):
    products = Product.get_all()
    if not products:
        print("\n⚠️ No products available in the store.")
        return
    
    print("\n🛍️ Available Products:")
    print("=" * 100)
    
    # Table header
    print(f"{'#':>2} | {'ID':>3} | {'Product Name':<25} | {'Category':<12} | {'Price':>12} | {'Stock':>5} | {'Rating':>6}")
    print("-" * 100)
    
    # Display products in table format
    for i, product in enumerate(products, 1):
        print(product.display_table_row(i))
    
    print("=" * 100)
    
    # Show category summary
    categories = {}
    for product in products:
        if product.category not in categories:
            categories[product.category] = 0
        categories[product.category] += 1
    
    print(f"\n📊 Available Categories:")
    for category, count in sorted(categories.items()):
        print(f"   🏷️ {category}: {count} items")
    
    print(f"\n💡 Total: {len(products)} products across {len(categories)} categories")
    
    # Keep adding products until user wants to stop
    while True:
        print("\n" + "-" * 50)
        add_to_cart = input("Would you like to add a product to cart? (y/n): ")
        if add_to_cart.lower() != 'y':
            break
            
        try:
            choice = int(input(f"Select product (1-{len(products)}): "))
            if 1 <= choice <= len(products):
                selected_product = products[choice - 1]
                quantity = int(input(f"Enter quantity for '{selected_product.name}': "))
                cart.add_item(selected_product.id, quantity)
                
                # Ask if they want to add more
                continue_adding = input("Add another product? (y/n): ")
                if continue_adding.lower() != 'y':
                    break
            else:
                print("❌ Invalid product selection.")
        except ValueError:
            print("❌ Please enter valid numbers.")


def search_products(cart):
    keyword = input("\n🔍 Enter product name or category to search: ")
    results = Product.search(keyword)
    
    if not results:
        print(f"❌ No products found matching '{keyword}'.")
        return
    
    print(f"\n🔎 Search Results for '{keyword}' ({len(results)} found):")
    print("=" * 100)
    
    # Table header
    print(f"{'#':>2} | {'ID':>3} | {'Product Name':<25} | {'Category':<12} | {'Price':>12} | {'Stock':>5} | {'Rating':>6}")
    print("-" * 100)
    
    # Display search results in table format
    for i, product in enumerate(results, 1):
        print(product.display_table_row(i))
    
    print("=" * 100)
    
    # Keep adding products until user wants to stop
    while True:
        print("\n" + "-" * 50)
        add_to_cart = input("Would you like to add a product to cart? (y/n): ")
        if add_to_cart.lower() != 'y':
            break
            
        try:
            choice = int(input(f"Select product (1-{len(results)}): "))
            if 1 <= choice <= len(results):
                selected_product = results[choice - 1]
                quantity = int(input(f"Enter quantity for '{selected_product.name}': "))
                cart.add_item(selected_product.id, quantity)
                
                # Ask if they want to add more
                continue_adding = input("Add another product from search results? (y/n): ")
                if continue_adding.lower() != 'y':
                    break
            else:
                print("❌ Invalid product selection.")
        except ValueError:
            print("❌ Please enter valid numbers.")


def cart_menu(cart):
    while True:
        # Always show cart contents first
        cart.view_cart()
        
        print("\n🛒 Cart Options")
        print("-" * 30)
        print("1. Add More Items")
        print("2. Reduce Item Quantity")
        print("3. Remove Item Completely")
        print("4. Clear Entire Cart")
        print("5. Proceed to Checkout")
        print("6. Back to Dashboard")
        
        choice = input("Choose an option (1-6): ")

        if choice == "1":
            add_item_to_cart(cart)
        elif choice == "2":
            reduce_item_quantity(cart)
        elif choice == "3":
            remove_item_completely(cart)
        elif choice == "4":
            confirm = input("Are you sure you want to clear the entire cart? (y/n): ")
            if confirm.lower() == "y":
                cart.clear_cart()
        elif choice == "5":
            checkout(cart)
        elif choice == "6":
            break
        else:
            print("❌ Invalid choice. Please try again.")


def add_item_to_cart(cart):
    """Add items to cart with user-friendly product selection"""
    products = Product.get_all()
    if not products:
        print("\n⚠️ No products available.")
        return
    
    print("\n🛍️ Select Product to Add:")
    print("=" * 100)
    
    # Table header
    print(f"{'#':>2} | {'ID':>3} | {'Product Name':<25} | {'Category':<12} | {'Price':>12} | {'Stock':>5} | {'Rating':>6}")
    print("-" * 100)
    
    # Display products in table format
    for i, product in enumerate(products, 1):
        print(product.display_table_row(i))
    
    print("=" * 100)
    
    # Keep adding products until user wants to stop
    while True:
        print("\n" + "-" * 50)
        try:
            choice = int(input(f"Select product (1-{len(products)}): "))
            if 1 <= choice <= len(products):
                selected_product = products[choice - 1]
                quantity = int(input(f"How many '{selected_product.name}' do you want to add? "))
                cart.add_item(selected_product.id, quantity)
                
                # Ask if they want to add more
                continue_adding = input("Add another product? (y/n): ")
                if continue_adding.lower() != 'y':
                    break
            else:
                print("❌ Invalid product selection.")
        except ValueError:
            print("❌ Please enter valid numbers.")


def reduce_item_quantity(cart):
    """Reduce quantity of items in cart"""
    from db import get_connection
    conn = get_connection()
    cur = conn.cursor()
    
    cur.execute("""
        SELECT c.id AS cart_id, p.name, c.quantity
        FROM carts c
        JOIN products p ON c.product_id = p.id
        WHERE c.user_id = ?
    """, (cart.user_id,))
    items = cur.fetchall()
    conn.close()
    
    if not items:
        print("🛒 Your cart is empty.")
        return
    
    print("\n🛒 Items in Your Cart:")
    print("-" * 40)
    for i, item in enumerate(items, 1):
        print(f"{i}. {item['name']} - Quantity: {item['quantity']}")
    
    try:
        choice = int(input(f"\nSelect item to reduce (1-{len(items)}): "))
        if 1 <= choice <= len(items):
            selected_item = items[choice - 1]
            current_qty = selected_item['quantity']
            
            if current_qty <= 1:
                print("❌ Cannot reduce further. Use 'Remove Item Completely' instead.")
                return
            
            reduce_by = int(input(f"How many '{selected_item['name']}' do you want to remove? (max {current_qty-1}): "))
            
            if 1 <= reduce_by < current_qty:
                new_qty = current_qty - reduce_by
                cart.update_item_quantity(selected_item['cart_id'], new_qty)
                print(f"✅ Reduced {selected_item['name']} quantity by {reduce_by}")
            else:
                print("❌ Invalid quantity. Please try again.")
        else:
            print("❌ Invalid selection.")
    except ValueError:
        print("❌ Please enter valid numbers.")


def remove_item_completely(cart):
    """Remove items completely from cart"""
    from db import get_connection
    conn = get_connection()
    cur = conn.cursor()
    
    cur.execute("""
        SELECT c.id AS cart_id, p.name, c.quantity
        FROM carts c
        JOIN products p ON c.product_id = p.id
        WHERE c.user_id = ?
    """, (cart.user_id,))
    items = cur.fetchall()
    conn.close()
    
    if not items:
        print("🛒 Your cart is empty.")
        return
    
    print("\n🛒 Items in Your Cart:")
    print("-" * 40)
    for i, item in enumerate(items, 1):
        print(f"{i}. {item['name']} - Quantity: {item['quantity']}")
    
    try:
        choice = int(input(f"\nSelect item to remove completely (1-{len(items)}): "))
        if 1 <= choice <= len(items):
            selected_item = items[choice - 1]
            confirm = input(f"Remove all {selected_item['quantity']} '{selected_item['name']}' from cart? (y/n): ")
            if confirm.lower() == "y":
                cart.remove_item(selected_item['cart_id'])
                print(f"✅ Removed {selected_item['name']} from cart")
        else:
            print("❌ Invalid selection.")
    except ValueError:
        print("❌ Please enter valid numbers.")


def checkout(cart):
    total = cart.get_total_price()
    if total == 0:
        print("⚠️ Your cart is empty. Add items before checkout.")
        return
    
    print(f"\n💰 Total Amount: {total} BDT")
    print("\nPayment Options:")
    print("1. 💵 Cash on Delivery")
    print("2. 💳 Card Payment")
    
    try:
        payment_choice = input("Select payment method (1-2): ")
        if payment_choice not in ["1", "2"]:
            print("❌ Invalid payment method.")
            return
        
        payment_method = "Cash on Delivery" if payment_choice == "1" else "Card Payment"
        
        # Place the order
        order_id = Order.place_order(cart.user_id)
        if order_id:
            print(f"\n✅ Order placed successfully!")
            print(f"🧾 Order ID: {order_id}")
            print(f"💳 Payment Method: {payment_method}")
            print(f"💰 Total: {total} BDT")
            print("📦 Your order will be processed soon!")
        
    except Exception as e:
        print(f"❌ Checkout failed: {e}")


def view_orders(user_id):
    orders = Order.list_user_orders(user_id)
    if not orders:
        print("\n📝 No orders found.")
        return
    
    print("\n📦 Your Order History:")
    print("-" * 60)
    for order in orders:
        print(f"\n🧾 Order #{order['id']}")
        print(f"   💰 Total: {order['total_amount']} BDT")
        print(f"   📊 Status: {order['status']}")
        print(f"   📅 Date: {order['created_at']}")
        
        # Show order items
        items = OrderItem.get_items_by_order(order['id'])
        print("   🛍️ Items:")
        for item in items:
            print(f"      - {item['name']} x{item['quantity']} @ {item['price']} BDT")


def review_products(user_id):
    # Get user's purchased products
    orders = Order.list_user_orders(user_id)
    if not orders:
        print("\n📝 You haven't made any purchases yet.")
        return
    
    print("\n⭐ Review Your Purchased Products")
    print("-" * 40)
    
    purchased_products = set()
    for order in orders:
        items = OrderItem.get_items_by_order(order['id'])
        for item in items:
            purchased_products.add((item['product_id'], item['name']))
    
    if not purchased_products:
        print("No products found in your orders.")
        return
    
    print("Your purchased products:")
    for pid, pname in purchased_products:
        print(f"  {pid} - {pname}")
    
    try:
        product_id = int(input("\nEnter product ID to review: "))
        
        if not any(pid == product_id for pid, _ in purchased_products):
            print("❌ You can only review products you've purchased.")
            return
        
        rating = int(input("Rating (1-5 stars): "))
        if rating < 1 or rating > 5:
            print("❌ Rating must be between 1 and 5.")
            return
        
        comment = input("Comment (optional): ")
        Review.add_review(user_id, product_id, rating, comment)
        
    except ValueError:
        print("❌ Please enter valid numbers.")


def manage_products():
    while True:
        print("\n📦 Product Management")
        print("-" * 30)
        print("1. Add New Product")
        print("2. View All Products")
        print("3. Update Product Stock")
        print("4. Add Sample Products")
        print("5. Back to Admin Dashboard")
        
        choice = input("Choose an option (1-5): ")
        
        if choice == "1":
            add_product()
        elif choice == "2":
            view_all_products()
        elif choice == "3":
            update_stock()
        elif choice == "4":
            add_more_sample_products()
        elif choice == "5":
            break
        else:
            print("❌ Invalid choice. Please try again.")


def add_product():
    print("\n➕ Add New Product")
    print("-" * 25)
    name = input("Product Name: ")
    category = input("Category: ")
    try:
        price = float(input("Price (BDT): "))
        stock = int(input("Stock Quantity: "))
        Product.add_product(name, category, price, stock)
    except ValueError:
        print("❌ Please enter valid numbers.")


def view_all_products():
    products = Product.get_all()
    if not products:
        print("\n⚠️ No products in the store.")
        print("💡 Use 'Add Sample Products' to populate your store!")
        return
    
    print(f"\n📦 All Products in Store ({len(products)} total):")
    print("=" * 100)
    
    # Table header
    print(f"{'#':>2} | {'ID':>3} | {'Product Name':<25} | {'Category':<12} | {'Price':>12} | {'Stock':>5} | {'Rating':>6}")
    print("-" * 100)
    
    # Display products in table format
    for i, product in enumerate(products, 1):
        print(product.display_table_row(i))
    
    print("=" * 100)
    
    # Show category summary
    categories = {}
    for product in products:
        if product.category not in categories:
            categories[product.category] = 0
        categories[product.category] += 1
    
    print(f"\n📊 Category Summary:")
    for category, count in sorted(categories.items()):
        print(f"   🏷️ {category}: {count} items")
    
    print(f"\n💡 Total: {len(products)} products across {len(categories)} categories")


def update_stock():
    while True:
        products = Product.get_all()
        if not products:
            print("\n⚠️ No products to update.")
            print("💡 Use 'Add Sample Products' to populate your store!")
            return
        
        print("\n📦 Update Product Stock")
        print("-" * 30)
        view_all_products()
        
        print("\nOptions:")
        print("1. Update Stock")
        print("2. Back to Product Management")
        
        choice = input("\nChoose an option (1-2): ")
        
        if choice == "1":
            try:
                product_id = int(input("\nEnter Product ID to update: "))
                new_stock = int(input("Enter new stock quantity: "))
                
                # Update stock in database
                from db import get_connection
                conn = get_connection()
                cur = conn.cursor()
                cur.execute("UPDATE products SET stock = ? WHERE id = ?", (new_stock, product_id))
                
                if cur.rowcount > 0:
                    conn.commit()
                    print("✅ Stock updated successfully!")
                else:
                    print("❌ Product not found.")
                
                conn.close()
                
            except ValueError:
                print("❌ Please enter valid numbers.")
        elif choice == "2":
            break
        else:
            print("❌ Invalid choice. Please try again.")


def view_sales_report():
    while True:
        print("\n📊 Sales Report")
        print("-" * 20)
        
        from db import get_connection
        conn = get_connection()
        cur = conn.cursor()
        
        # Total sales
        cur.execute("SELECT COUNT(*) as total_orders, SUM(total_amount) as total_revenue FROM orders")
        sales_data = cur.fetchone()
        
        print(f"📈 Total Orders: {sales_data['total_orders']}")
        print(f"💰 Total Revenue: {sales_data['total_revenue'] or 0} BDT")
        
        # Top products
        cur.execute("""
            SELECT p.name, SUM(oi.quantity) as total_sold, SUM(oi.quantity * oi.price) as revenue
            FROM order_items oi
            JOIN products p ON oi.product_id = p.id
            GROUP BY p.id, p.name
            ORDER BY total_sold DESC
            LIMIT 5
        """)
        top_products = cur.fetchall()
        
        if top_products:
            print("\n🏆 Top Selling Products:")
            for product in top_products:
                print(f"  {product['name']}: {product['total_sold']} units, {product['revenue']} BDT")
        else:
            print("\n📝 No sales data available yet.")
        
        conn.close()
        
        print("\nOptions:")
        print("1. Refresh Report")
        print("2. Back to Admin Dashboard")
        
        choice = input("\nChoose an option (1-2): ")
        if choice == "2":
            break
        elif choice != "1":
            print("❌ Invalid choice. Please try again.")


def manage_customers():
    while True:
        print("\n👥 Customer Management")
        print("-" * 30)
        
        from db import get_connection
        conn = get_connection()
        cur = conn.cursor()
        
        cur.execute("SELECT id, username, email, role FROM users WHERE role = 'customer'")
        customers = cur.fetchall()
        
        if not customers:
            print("No customers registered yet.")
            print("💡 Customers will appear here once they register!")
        else:
            print(f"Registered Customers ({len(customers)} total):")
            print("-" * 60)
            print(f"{'ID':>3} | {'Username':<15} | {'Email':<25}")
            print("-" * 60)
            for customer in customers:
                print(f"{customer['id']:3d} | {customer['username']:<15} | {customer['email']:<25}")
        
        conn.close()
        
        print("\nOptions:")
        print("1. Refresh Customer List")
        print("2. Back to Admin Dashboard")
        
        choice = input("\nChoose an option (1-2): ")
        if choice == "2":
            break
        elif choice != "1":
            print("❌ Invalid choice. Please try again.")


def view_all_orders():
    while True:
        print("\n📋 All Orders")
        print("-" * 20)
        
        from db import get_connection
        conn = get_connection()
        cur = conn.cursor()
        
        cur.execute("""
            SELECT o.id, u.username, o.total_amount, o.status, o.created_at
            FROM orders o
            JOIN users u ON o.user_id = u.id
            ORDER BY o.created_at DESC
        """)
        orders = cur.fetchall()
        
        if not orders:
            print("No orders found.")
            print("💡 Orders will appear here once customers start shopping!")
        else:
            print(f"📦 Total Orders: {len(orders)}")
            print("-" * 60)
            print(f"{'Order ID':>8} | {'Customer':<15} | {'Amount':>10} | {'Status':<15} | {'Date':<12}")
            print("-" * 60)
            
            for order in orders:
                date_str = order['created_at'][:10] if order['created_at'] else "N/A"
                print(f"{order['id']:8d} | {order['username']:<15} | {order['total_amount']:8.1f} BDT | {order['status']:<15} | {date_str:<12}")
        
        conn.close()
        
        print("\nOptions:")
        print("1. Refresh Order List")
        print("2. View Order Details")
        print("3. View Customer Order History")
        print("4. Back to Admin Dashboard")
        
        choice = input("\nChoose an option (1-4): ")
        if choice == "1":
            continue
        elif choice == "2":
            view_order_details()
        elif choice == "3":
            view_customer_order_history()
        elif choice == "4":
            break
        else:
            print("❌ Invalid choice. Please try again.")


def view_order_details():
    """View detailed information for a specific order"""
    from db import get_connection
    conn = get_connection()
    cur = conn.cursor()
    
    # Get all orders for selection
    cur.execute("""
        SELECT o.id, u.username, o.total_amount, o.status, o.created_at
        FROM orders o
        JOIN users u ON o.user_id = u.id
        ORDER BY o.created_at DESC
    """)
    orders = cur.fetchall()
    
    if not orders:
        print("\n⚠️ No orders found.")
        conn.close()
        return
    
    print("\n📋 Select Order to View Details:")
    print("-" * 60)
    print(f"{'Order ID':>8} | {'Customer':<15} | {'Amount':>10} | {'Status':<15} | {'Date':<12}")
    print("-" * 60)
    
    for order in orders:
        date_str = order['created_at'][:10] if order['created_at'] else "N/A"
        print(f"{order['id']:8d} | {order['username']:<15} | {order['total_amount']:8.1f} BDT | {order['status']:<15} | {date_str:<12}")
    
    try:
        order_id = int(input(f"\nEnter Order ID to view details (1-{orders[-1]['id']}): "))
        
        # Get order details
        cur.execute("""
            SELECT o.id, u.username, u.email, o.total_amount, o.status, o.created_at
            FROM orders o
            JOIN users u ON o.user_id = u.id
            WHERE o.id = ?
        """, (order_id,))
        order_info = cur.fetchone()
        
        if not order_info:
            print("❌ Order not found.")
            conn.close()
            return
        
        # Get order items
        cur.execute("""
            SELECT p.name, oi.quantity, oi.price, (oi.quantity * oi.price) as line_total
            FROM order_items oi
            JOIN products p ON oi.product_id = p.id
            WHERE oi.order_id = ?
        """, (order_id,))
        order_items = cur.fetchall()
        
        # Display order details
        print(f"\n🧾 Order #{order_info['id']} Details")
        print("=" * 60)
        print(f"👤 Customer: {order_info['username']}")
        print(f"📧 Email: {order_info['email']}")
        print(f"💰 Total Amount: {order_info['total_amount']} BDT")
        print(f"📊 Status: {order_info['status']}")
        print(f"📅 Order Date: {order_info['created_at']}")
        
        print(f"\n🛍️ Order Items ({len(order_items)} items):")
        print("-" * 70)
        print(f"{'Product Name':<25} | {'Qty':>4} | {'Price':>10} | {'Total':>10}")
        print("-" * 70)
        
        total_check = 0
        for item in order_items:
            print(f"{item['name']:<25} | {item['quantity']:4d} | {item['price']:8.1f} BDT | {item['line_total']:8.1f} BDT")
            total_check += item['line_total']
        
        print("-" * 70)
        print(f"{'TOTAL':<25} | {'':4} | {'':10} | {total_check:8.1f} BDT")
        
        conn.close()
        
        # Show options after displaying details
        print("\nOptions:")
        print("1. View Another Order")
        print("2. Back to Order Management")
        
        choice = input("\nChoose an option (1-2): ")
        if choice == "1":
            view_order_details()  # Recursive call to view another order
        elif choice == "2":
            return
        else:
            print("❌ Invalid choice. Returning to order management.")
        
    except ValueError:
        print("❌ Please enter a valid order ID.")
        conn.close()


def view_customer_order_history():
    """View all orders for a specific customer"""
    from db import get_connection
    conn = get_connection()
    cur = conn.cursor()
    
    # Get all customers who have orders
    cur.execute("""
        SELECT DISTINCT u.id, u.username, u.email, COUNT(o.id) as order_count
        FROM users u
        JOIN orders o ON u.id = o.user_id
        WHERE u.role = 'customer'
        GROUP BY u.id, u.username, u.email
        ORDER BY order_count DESC
    """)
    customers = cur.fetchall()
    
    if not customers:
        print("\n⚠️ No customers with orders found.")
        conn.close()
        return
    
    print("\n👥 Select Customer to View Order History:")
    print("-" * 70)
    print(f"{'Customer ID':>11} | {'Username':<15} | {'Email':<25} | {'Orders':>6}")
    print("-" * 70)
    
    for customer in customers:
        print(f"{customer['id']:11d} | {customer['username']:<15} | {customer['email']:<25} | {customer['order_count']:6d}")
    
    try:
        customer_id = int(input(f"\nEnter Customer ID to view order history: "))
        
        # Get customer details
        cur.execute("SELECT * FROM users WHERE id = ? AND role = 'customer'", (customer_id,))
        customer_info = cur.fetchone()
        
        if not customer_info:
            print("❌ Customer not found.")
            conn.close()
            return
        
        # Get customer's orders
        cur.execute("""
            SELECT o.id, o.total_amount, o.status, o.created_at
            FROM orders o
            WHERE o.user_id = ?
            ORDER BY o.created_at DESC
        """, (customer_id,))
        customer_orders = cur.fetchall()
        
        # Display customer information
        print(f"\n👤 Customer Information")
        print("=" * 50)
        print(f"Username: {customer_info['username']}")
        print(f"Email: {customer_info['email']}")
        print(f"Address: {customer_info['address'] or 'Not provided'}")
        print(f"Total Orders: {len(customer_orders)}")
        
        if customer_orders:
            total_spent = sum(order['total_amount'] for order in customer_orders)
            print(f"Total Spent: {total_spent} BDT")
            
            print(f"\n📦 Order History:")
            print("-" * 60)
            print(f"{'Order ID':>8} | {'Amount':>10} | {'Status':<15} | {'Date':<12}")
            print("-" * 60)
            
            for order in customer_orders:
                date_str = order['created_at'][:10] if order['created_at'] else "N/A"
                print(f"{order['id']:8d} | {order['total_amount']:8.1f} BDT | {order['status']:<15} | {date_str:<12}")
            
            # Ask if they want to see details of a specific order
            while True:
                print("\nOptions:")
                print("1. View Details of Specific Order")
                print("2. Back to Order Management")
                
                choice = input("Choose an option (1-2): ")
                if choice == "1":
                    try:
                        order_id = int(input("Enter Order ID to view details: "))
                        # Reuse the view_order_details logic for this specific order
                        cur.execute("""
                            SELECT p.name, oi.quantity, oi.price, (oi.quantity * oi.price) as line_total
                            FROM order_items oi
                            JOIN products p ON oi.product_id = p.id
                            WHERE oi.order_id = ? AND oi.order_id IN (
                                SELECT id FROM orders WHERE user_id = ?
                            )
                        """, (order_id, customer_id))
                        order_items = cur.fetchall()
                        
                        if order_items:
                            print(f"\n🧾 Order #{order_id} Items:")
                            print("-" * 70)
                            print(f"{'Product Name':<25} | {'Qty':>4} | {'Price':>10} | {'Total':>10}")
                            print("-" * 70)
                            
                            for item in order_items:
                                print(f"{item['name']:<25} | {item['quantity']:4d} | {item['price']:8.1f} BDT | {item['line_total']:8.1f} BDT")
                            
                            # Show options after displaying order details
                            print("\nOptions:")
                            print("1. View Another Order from This Customer")
                            print("2. Back to Customer Order History")
                            
                            detail_choice = input("Choose an option (1-2): ")
                            if detail_choice == "1":
                                continue  # Continue the loop to view another order
                            elif detail_choice == "2":
                                break  # Break out of the inner loop
                        else:
                            print("❌ Order not found or doesn't belong to this customer.")
                            
                    except ValueError:
                        print("❌ Please enter a valid order ID.")
                elif choice == "2":
                    break  # Break out of the inner loop
                else:
                    print("❌ Invalid choice. Please try again.")
        else:
            print("\n📝 No orders found for this customer.")
        
        conn.close()
        
    except ValueError:
        print("❌ Please enter a valid customer ID.")
        conn.close()


def create_admin_account():
    """Create a default admin account if none exists"""
    from db import get_connection
    conn = get_connection()
    cur = conn.cursor()
    
    cur.execute("SELECT COUNT(*) FROM users WHERE role = 'admin'")
    admin_count = cur.fetchone()[0]
    
    if admin_count == 0:
        print("\n🔧 Setting up admin account...")
        username = input("Create admin username: ")
        password = input("Create admin password: ")
        email = input("Admin email: ")
        
        User.signup(username, password, email, "admin")
        print("✅ Admin account created successfully!")
    
    conn.close()


def add_sample_products():
    """Add sample grocery products if none exist"""
    products = Product.get_all()
    if not products:
        print("\n🛒 Adding comprehensive grocery product catalog...")
        _add_comprehensive_products()
    else:
        print(f"\n📦 Database already has {len(products)} products.")
        print("💡 Use Admin → Product Management → Add Sample Products to add more!")


def _add_comprehensive_products():
    """Add the comprehensive product catalog"""
    sample_products = [
            # Dairy Products
            ("Fresh Milk (1L)", "Dairy", 60.0, 50),
            ("Eggs (Dozen)", "Dairy", 120.0, 40),
            ("Butter (250g)", "Dairy", 80.0, 30),
            ("Cheese (200g)", "Dairy", 150.0, 25),
            ("Yogurt (500g)", "Dairy", 45.0, 35),
            
            # Bakery Items
            ("White Bread", "Bakery", 25.0, 30),
            ("Brown Bread", "Bakery", 30.0, 25),
            ("Croissants (6pcs)", "Bakery", 120.0, 20),
            ("Cookies (200g)", "Bakery", 80.0, 40),
            ("Cake (1kg)", "Bakery", 300.0, 10),
            
            # Grains & Cereals
            ("Rice (1kg)", "Grains", 80.0, 25),
            ("Wheat Flour (1kg)", "Grains", 60.0, 30),
            ("Oats (500g)", "Grains", 90.0, 20),
            ("Pasta (500g)", "Grains", 70.0, 35),
            ("Cereal (400g)", "Grains", 120.0, 25),
            
            # Meat & Poultry
            ("Chicken (1kg)", "Meat", 350.0, 15),
            ("Beef (1kg)", "Meat", 600.0, 10),
            ("Fish (1kg)", "Meat", 400.0, 12),
            ("Sausages (500g)", "Meat", 200.0, 20),
            ("Bacon (250g)", "Meat", 180.0, 15),
            
            # Vegetables
            ("Tomatoes (1kg)", "Vegetables", 40.0, 60),
            ("Onions (1kg)", "Vegetables", 35.0, 45),
            ("Potatoes (1kg)", "Vegetables", 30.0, 50),
            ("Carrots (1kg)", "Vegetables", 45.0, 40),
            ("Cabbage (1pc)", "Vegetables", 25.0, 30),
            ("Spinach (250g)", "Vegetables", 20.0, 35),
            ("Bell Peppers (1kg)", "Vegetables", 80.0, 25),
            ("Cucumber (1kg)", "Vegetables", 35.0, 30),
            
            # Fruits
            ("Bananas (1kg)", "Fruits", 50.0, 35),
            ("Apples (1kg)", "Fruits", 120.0, 20),
            ("Oranges (1kg)", "Fruits", 80.0, 30),
            ("Grapes (1kg)", "Fruits", 150.0, 15),
            ("Mangoes (1kg)", "Fruits", 100.0, 25),
            ("Strawberries (250g)", "Fruits", 120.0, 20),
            ("Pineapple (1pc)", "Fruits", 60.0, 15),
            ("Watermelon (1pc)", "Fruits", 80.0, 10),
            
            # Beverages
            ("Orange Juice (1L)", "Beverages", 80.0, 25),
            ("Apple Juice (1L)", "Beverages", 75.0, 20),
            ("Coffee (250g)", "Beverages", 200.0, 30),
            ("Tea (100 bags)", "Beverages", 150.0, 40),
            ("Soft Drink (2L)", "Beverages", 60.0, 50),
            ("Water Bottle (1L)", "Beverages", 25.0, 100),
            
            # Snacks & Sweets
            ("Chips (150g)", "Snacks", 40.0, 60),
            ("Chocolate Bar", "Snacks", 50.0, 45),
            ("Nuts (200g)", "Snacks", 120.0, 30),
            ("Candy (100g)", "Snacks", 30.0, 50),
            ("Ice Cream (500ml)", "Snacks", 80.0, 25),
            
            # Spices & Condiments
            ("Salt (500g)", "Spices", 15.0, 40),
            ("Sugar (1kg)", "Spices", 60.0, 30),
            ("Black Pepper (50g)", "Spices", 80.0, 25),
            ("Garlic (100g)", "Spices", 30.0, 35),
            ("Ginger (100g)", "Spices", 25.0, 30),
            ("Cooking Oil (1L)", "Spices", 120.0, 20),
            ("Soy Sauce (500ml)", "Spices", 60.0, 25),
            
            # Frozen Foods
            ("Frozen Pizza", "Frozen", 200.0, 15),
            ("Frozen Vegetables (500g)", "Frozen", 80.0, 20),
            ("Ice Cream (1L)", "Frozen", 120.0, 18),
            ("Frozen Chicken Wings", "Frozen", 180.0, 12),
            
            # Health & Personal Care
            ("Shampoo (400ml)", "Personal Care", 150.0, 20),
            ("Soap (100g)", "Personal Care", 30.0, 50),
            ("Toothpaste (100g)", "Personal Care", 80.0, 30),
            ("Tissue Paper (4 rolls)", "Personal Care", 60.0, 40),
            ("Vitamins (30 tablets)", "Health", 200.0, 25)
        ]
        
    for name, category, price, stock in sample_products:
            Product.add_product(name, category, price, stock)
        
            print("✅ Added 50+ grocery products across 10 categories!")
            print("📦 Categories: Dairy, Bakery, Grains, Meat, Vegetables, Fruits, Beverages, Snacks, Spices, Frozen, Personal Care")


def add_more_sample_products():
    """Allow admin to add comprehensive sample products for testing"""
    print("\n🛒 Add Sample Products")
    print("-" * 30)
    print("This will add a comprehensive grocery product catalog:")
    
    # Check if products already exist
    existing_products = Product.get_all()
    if existing_products:
        print(f"\n📦 You currently have {len(existing_products)} products in your store.")
        choice = input("Do you want to add more products? (y/n): ")
        if choice.lower() != 'y':
            print("❌ Operation cancelled.")
            return
    
    print("\n🛍️ Adding comprehensive grocery catalog...")
    _add_comprehensive_products()
    
    # Also add the additional products
    additional_products = [
        # More Dairy
        ("Cottage Cheese (200g)", "Dairy", 100.0, 20),
        ("Cream (250ml)", "Dairy", 70.0, 25),
        ("Mozzarella (150g)", "Dairy", 120.0, 15),
        
        # More Bakery
        ("Bagels (6pcs)", "Bakery", 90.0, 20),
        ("Muffins (4pcs)", "Bakery", 80.0, 15),
        ("Donuts (6pcs)", "Bakery", 100.0, 18),
        
        # More Meat
        ("Lamb (1kg)", "Meat", 800.0, 8),
        ("Pork (1kg)", "Meat", 450.0, 12),
        ("Shrimp (500g)", "Meat", 300.0, 10),
        
        # More Vegetables
            ("Broccoli (1kg)", "Vegetables", 60.0, 25),
        ("Cauliflower (1pc)", "Vegetables", 40.0, 20),
        ("Green Beans (500g)", "Vegetables", 35.0, 30),
        ("Mushrooms (250g)", "Vegetables", 50.0, 20),
        
        # More Fruits
        ("Pears (1kg)", "Fruits", 100.0, 20),
        ("Peaches (1kg)", "Fruits", 90.0, 15),
        ("Cherries (500g)", "Fruits", 200.0, 12),
        ("Kiwi (6pcs)", "Fruits", 80.0, 18),
        
        # More Beverages
        ("Energy Drink", "Beverages", 40.0, 30),
        ("Green Tea (20 bags)", "Beverages", 100.0, 25),
        ("Hot Chocolate (200g)", "Beverages", 120.0, 20),
        
        # More Snacks
        ("Popcorn (100g)", "Snacks", 25.0, 40),
        ("Pretzels (200g)", "Snacks", 45.0, 35),
        ("Granola Bars (6pcs)", "Snacks", 80.0, 25),
        
        # More Spices
        ("Cumin (100g)", "Spices", 60.0, 20),
        ("Turmeric (100g)", "Spices", 50.0, 25),
        ("Cinnamon (50g)", "Spices", 40.0, 30),
        ("Honey (500g)", "Spices", 150.0, 15),
        
        # More Frozen
        ("Frozen Berries (300g)", "Frozen", 100.0, 20),
        ("Frozen Corn (500g)", "Frozen", 60.0, 25),
        ("Frozen Fries (1kg)", "Frozen", 80.0, 18),
        
        # More Personal Care
        ("Conditioner (400ml)", "Personal Care", 120.0, 20),
        ("Body Lotion (250ml)", "Personal Care", 100.0, 25),
        ("Deodorant (150ml)", "Personal Care", 80.0, 30),
        ("Razor (4pcs)", "Personal Care", 60.0, 20)
    ]
    
    confirm = input(f"\nAdd {len(additional_products)} more products? (y/n): ")
    if confirm.lower() == 'y':
        for name, category, price, stock in additional_products:
            Product.add_product(name, category, price, stock)
        
        print(f"✅ Added {len(additional_products)} more products!")
        print("📦 Your store now has a comprehensive product catalog for testing!")
    else:
        print("❌ Operation cancelled.")


def main():
    print("🏪 Initializing Grocery Store Management System...")
    init_db()
    
    # Import and run database migration
    from db import migrate_database
    migrate_database()
    
    create_admin_account()
    add_sample_products()
    
    current_user = None
    while True:
        if not current_user:
            main_menu()
            choice = input("Choose an option (1-4): ")
            
            if choice == "1":
                customer_signup()
            elif choice == "2":
                customer_login()
            elif choice == "3":
                admin_login()
            elif choice == "4":
                print("👋 Thank you for using Grocery Store Management System!")
                break
            else:
                print("❌ Invalid choice. Please try again.")
        else:
            # This shouldn't happen with the new design, but keeping for safety
            current_user = None


if __name__ == "__main__":
    main()