import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_NAME = os.path.join(BASE_DIR, "amazon_clone.db")

def init_db():
    if os.path.exists(DB_NAME):
        os.remove(DB_NAME)

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # Create Products Table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            description TEXT,
            price REAL NOT NULL,
            image_url TEXT,
            category TEXT,
            rating REAL,
            reviews_count INTEGER
        )
    ''')

    # Seed Data
    products = [
        ("MacBook Pro 14", "M3 Pro chip, 18GB Memory, 512GB SSD - Space Black", 1999.00, "images/macbook_pro_14.png", "Laptops", 4.8, 120),
        ("Dell XPS 13", "13.4 inch FHD+, Intel Core i7, 16GB RAM, 512GB SSD", 1149.00, "images/dell_xps_13.png", "Laptops", 4.5, 85),
        ("iPhone 15 Pro", "Titanium design, A17 Pro chip, 128GB - Natural Titanium", 999.00, "images/iphone_15_pro.png", "Mobiles", 4.9, 340),
        ("Samsung Galaxy S24 Ultra", "AI Phone, 256GB, Titanium Gray", 1299.00, "images/galaxy_s24.png", "Mobiles", 4.7, 210),
        ("Sony WH-1000XM5", "Wireless Noise Cancelling Headphones, 30hr Battery Life - Black", 348.00, "images/sony_headphones.png", "Audio", 4.6, 1500),
        ("Logitech MX Master 3S", "Performance Wireless Mouse, Ultra-fast Scrolling, Ergo Design", 99.99, "images/logitech_mouse.png", "Accessories", 4.9, 5000),
        ("Kindle Paperwhite", "16 GB, Now with a 6.8 display and adjustable warm light", 149.99, "images/kindle.png", "Electronics", 4.8, 8900),
        ("PlayStation 5 Console", "Slim Edition", 499.00, "images/ps5.png", "Gaming", 4.9, 2500),
    ]

    cursor.executemany('''
        INSERT INTO products (name, description, price, image_url, category, rating, reviews_count)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', products)

    conn.commit()
    conn.close()
    print(f"Database {DB_NAME} initialized and seeded successfully.")

if __name__ == "__main__":
    init_db()
