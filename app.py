from flask import Flask, render_template, request, redirect, url_for
import sqlite3
from datetime import datetime
import os

app = Flask(__name__)

# Initialize database (run on import)
def init_db():
    with sqlite3.connect('food_delivery.db') as conn:
        c = conn.cursor()
        c.execute('''CREATE TABLE IF NOT EXISTS menu 
                    (id INTEGER PRIMARY KEY, name TEXT, price REAL)''')
        c.execute('''CREATE TABLE IF NOT EXISTS orders 
                    (id INTEGER PRIMARY KEY, customer_name TEXT, item_id INTEGER, 
                     quantity INTEGER, status TEXT, order_time TEXT)''')
        # Add sample menu items if table is empty
        c.execute("SELECT COUNT(*) FROM menu")
        if c.fetchone()[0] == 0:
            c.executemany("INSERT INTO menu (name, price) VALUES (?, ?)",
                         [("Pizza", 12.99), ("Burger", 8.99), ("Salad", 6.99)])
        conn.commit()

init_db()  # Call it here

# Home page with menu
@app.route('/')
def index():
    with sqlite3.connect('food_delivery.db') as conn:
        c = conn.cursor()
        c.execute("SELECT * FROM menu")
        menu_items = c.fetchall()
    return render_template('index.html', menu_items=menu_items)

# Place order
@app.route('/order', methods=['POST'])
def place_order():
    customer_name = request.form['customer_name']
    item_id = request.form['item_id']
    quantity = request.form['quantity']
    order_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    with sqlite3.connect('food_delivery.db') as conn:
        c = conn.cursor()
        c.execute("INSERT INTO orders (customer_name, item_id, quantity, status, order_time) VALUES (?, ?, ?, ?, ?)",
                 (customer_name, item_id, quantity, "Pending", order_time))
        conn.commit()
    
    return redirect(url_for('track_order'))

# Track orders
@app.route('/track')
def track_order():
    with sqlite3.connect('food_delivery.db') as conn:
        c = conn.cursor()
        c.execute('''SELECT orders.id, orders.customer_name, menu.name, orders.quantity, 
                    orders.status, orders.order_time 
                    FROM orders JOIN menu ON orders.item_id = menu.id''')
        orders = c.fetchall()
    return render_template('track.html', orders=orders)

if __name__ == '__main__':
    # For local testing only
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)