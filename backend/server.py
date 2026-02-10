import http.server
import socketserver
import json
import sqlite3
from urllib.parse import urlparse, parse_qs
import os

PORT = 8000
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_NAME = os.path.join(BASE_DIR, "amazon_clone.db")
WEB_ROOT = os.path.join(BASE_DIR, "../frontend")

class AmazonRequestHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        parsed_path = urlparse(self.path)
        
        if parsed_path.path == '/api/products':
            self.handle_get_products(parsed_path.query)
        else:
            # Serve static files
            if self.path == '/':
                self.path = '/index.html'
            return http.server.SimpleHTTPRequestHandler.do_GET(self)

    def do_POST(self):
        parsed_path = urlparse(self.path)
        content_length = int(self.headers['Content-Length'])
        post_data = self.rfile.read(content_length)
        
        if parsed_path.path == '/api/products':
            self.handle_create_product(post_data)
        elif parsed_path.path == '/api/cart':
             self.handle_add_to_cart(post_data)
        else:
            self.send_error(404, "Not Found")

    def handle_get_products(self, query_string):
        params = parse_qs(query_string)
        search_term = params.get('q', [None])[0]

        conn = sqlite3.connect(DB_NAME)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        if search_term:
            query = "SELECT * FROM products WHERE name LIKE ? OR description LIKE ? OR category LIKE ?"
            term = f"%{search_term}%"
            cursor.execute(query, (term, term, term))
        else:
            cursor.execute("SELECT * FROM products")
        
        rows = cursor.fetchall()
        products = [dict(row) for row in rows]
        conn.close()

        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.end_headers()
        self.wfile.write(json.dumps(products).encode('utf-8'))

    def handle_create_product(self, post_data):
        try:
            data = json.loads(post_data.decode('utf-8'))
            # Validation logic would go here
            
            conn = sqlite3.connect(DB_NAME)
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO products (name, description, price, image_url, category, rating, reviews_count)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (data['name'], data.get('description', ''), data['price'], data.get('image_url', ''), data.get('category', 'General'), 0.0, 0))
            
            new_id = cursor.lastrowid
            conn.commit()
            conn.close()

            self.send_response(201)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({"id": new_id, "message": "Product created"}).encode('utf-8'))
        except Exception as e:
            self.send_error(400, f"Bad Request: {str(e)}")

    def handle_add_to_cart(self, post_data):
        # Mock cart functionality - in a real app this would use sessions/users
        data = json.loads(post_data.decode('utf-8'))
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.end_headers()
        self.wfile.write(json.dumps({"message": "Added to cart", "product_id": data.get('product_id')}).encode('utf-8'))

print(f"Starting server on port {PORT}...")
os.chdir(WEB_ROOT)
with socketserver.TCPServer(("", PORT), AmazonRequestHandler) as httpd:
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping server...")
        httpd.server_close()
