from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
import sqlite3
import os
import json
from datetime import datetime, timedelta
import requests

app = Flask(__name__)
app.config['JWT_SECRET_KEY'] = os.environ.get('JWT_SECRET_KEY', 'your-secret-key-change-in-production')
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(hours=24)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

CORS(app)
jwt = JWTManager(app)

# Initialize database
def init_db():
    conn = sqlite3.connect('krishi_sahayak.db')
    c = conn.cursor()
    
    # Users table
    c.execute('''CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        email TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        role TEXT NOT NULL DEFAULT 'farmer',
        phone TEXT,
        location TEXT,
        language TEXT DEFAULT 'hindi',
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )''')
    
    # Crops table
    c.execute('''CREATE TABLE IF NOT EXISTS crops (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        hindi_name TEXT,
        season TEXT,
        duration_days INTEGER,
        water_requirement TEXT,
        temperature_range TEXT,
        soil_type TEXT,
        description TEXT
    )''')
    
    # Crop Advisory table
    c.execute('''CREATE TABLE IF NOT EXISTS crop_advisory (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        crop_id INTEGER,
        advisory_text TEXT,
        advisory_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (user_id) REFERENCES users(id),
        FOREIGN KEY (crop_id) REFERENCES crops(id)
    )''')
    
    # Marketplace - Products table
    c.execute('''CREATE TABLE IF NOT EXISTS marketplace_products (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        seller_id INTEGER,
        name TEXT NOT NULL,
        category TEXT NOT NULL,
        description TEXT,
        price REAL NOT NULL,
        quantity REAL,
        unit TEXT,
        image_url TEXT,
        location TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (seller_id) REFERENCES users(id)
    )''')
    
    # Orders table
    c.execute('''CREATE TABLE IF NOT EXISTS orders (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        buyer_id INTEGER,
        product_id INTEGER,
        quantity REAL,
        total_price REAL,
        status TEXT DEFAULT 'pending',
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (buyer_id) REFERENCES users(id),
        FOREIGN KEY (product_id) REFERENCES marketplace_products(id)
    )''')
    
    # Pest/Disease Reports table
    c.execute('''CREATE TABLE IF NOT EXISTS pest_reports (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        crop_id INTEGER,
        image_url TEXT,
        pest_type TEXT,
        description TEXT,
        severity TEXT,
        treatment TEXT,
        reported_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (user_id) REFERENCES users(id),
        FOREIGN KEY (crop_id) REFERENCES crops(id)
    )''')
    
    # Weather cache table
    c.execute('''CREATE TABLE IF NOT EXISTS weather_cache (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        location TEXT,
        data TEXT,
        cached_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )''')
    
    # Community posts table
    c.execute('''CREATE TABLE IF NOT EXISTS community_posts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        title TEXT NOT NULL,
        content TEXT,
        category TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (user_id) REFERENCES users(id)
    )''')
    
    # Insert default crops
    default_crops = [
        ('Wheat', 'गेहूं', 'Rabi', 120, 'Moderate', '20-25°C', 'Loamy', 'Main rabi crop'),
        ('Rice', 'चावल', 'Kharif', 120, 'High', '25-30°C', 'Clayey', 'Main kharif crop'),
        ('Cotton', 'कपास', 'Kharif', 180, 'Moderate', '25-35°C', 'Black soil', 'Cash crop'),
        ('Sugarcane', 'गन्ना', 'Perennial', 365, 'High', '26-32°C', 'Heavy soil', 'Cash crop'),
        ('Mustard', 'सरसों', 'Rabi', 90, 'Low', '15-25°C', 'Loamy', 'Oilseed crop'),
        ('Potato', 'आलू', 'Rabi', 90, 'Moderate', '15-25°C', 'Sandy loam', 'Vegetable crop'),
    ]
    
    c.execute('SELECT COUNT(*) FROM crops')
    if c.fetchone()[0] == 0:
        c.executemany('INSERT INTO crops (name, hindi_name, season, duration_days, water_requirement, temperature_range, soil_type, description) VALUES (?, ?, ?, ?, ?, ?, ?, ?)', default_crops)
    
    conn.commit()
    conn.close()

# Ensure upload directory exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Helper function to get database connection
def get_db():
    conn = sqlite3.connect('krishi_sahayak.db')
    conn.row_factory = sqlite3.Row
    return conn

# Routes

@app.route('/api/register', methods=['POST'])
def register():
    data = request.json
    username = data.get('username')
    email = data.get('email')
    password = data.get('password')
    role = data.get('role', 'farmer')
    phone = data.get('phone', '')
    location = data.get('location', '')
    language = data.get('language', 'hindi')
    
    if not username or not email or not password:
        return jsonify({'error': 'Missing required fields'}), 400
    
    conn = get_db()
    c = conn.cursor()
    
    try:
        hashed_password = generate_password_hash(password)
        c.execute('INSERT INTO users (username, email, password, role, phone, location, language) VALUES (?, ?, ?, ?, ?, ?, ?)',
                  (username, email, hashed_password, role, phone, location, language))
        conn.commit()
        user_id = c.lastrowid
        conn.close()
        
        access_token = create_access_token(identity={'id': user_id, 'username': username, 'role': role})
        return jsonify({'token': access_token, 'user': {'id': user_id, 'username': username, 'role': role, 'email': email}}), 201
    except sqlite3.IntegrityError:
        conn.close()
        return jsonify({'error': 'Username or email already exists'}), 400

@app.route('/api/login', methods=['POST'])
def login():
    data = request.json
    username = data.get('username')
    password = data.get('password')
    
    if not username or not password:
        return jsonify({'error': 'Missing username or password'}), 400
    
    conn = get_db()
    c = conn.cursor()
    c.execute('SELECT * FROM users WHERE username = ? OR email = ?', (username, username))
    user = c.fetchone()
    conn.close()
    
    if user and check_password_hash(user['password'], password):
        access_token = create_access_token(identity={'id': user['id'], 'username': user['username'], 'role': user['role']})
        return jsonify({
            'token': access_token,
            'user': {
                'id': user['id'],
                'username': user['username'],
                'role': user['role'],
                'email': user['email'],
                'location': user['location']
            }
        }), 200
    else:
        return jsonify({'error': 'Invalid credentials'}), 401

@app.route('/api/profile', methods=['GET'])
@jwt_required()
def get_profile():
    current_user = get_jwt_identity()
    conn = get_db()
    c = conn.cursor()
    c.execute('SELECT id, username, email, role, phone, location, language FROM users WHERE id = ?', (current_user['id'],))
    user = c.fetchone()
    conn.close()
    
    if user:
        return jsonify(dict(user)), 200
    return jsonify({'error': 'User not found'}), 404

@app.route('/api/crops', methods=['GET'])
def get_crops():
    conn = get_db()
    c = conn.cursor()
    c.execute('SELECT * FROM crops')
    crops = [dict(row) for row in c.fetchall()]
    conn.close()
    return jsonify(crops), 200

@app.route('/api/crop-advisory', methods=['POST'])
@jwt_required()
def create_advisory():
    current_user = get_jwt_identity()
    data = request.json
    crop_id = data.get('crop_id')
    advisory_text = data.get('advisory_text')
    
    if not crop_id or not advisory_text:
        return jsonify({'error': 'Missing required fields'}), 400
    
    conn = get_db()
    c = conn.cursor()
    c.execute('INSERT INTO crop_advisory (user_id, crop_id, advisory_text) VALUES (?, ?, ?)',
              (current_user['id'], crop_id, advisory_text))
    conn.commit()
    advisory_id = c.lastrowid
    conn.close()
    
    return jsonify({'id': advisory_id, 'message': 'Advisory created successfully'}), 201

@app.route('/api/crop-advisory/<int:user_id>', methods=['GET'])
@jwt_required()
def get_user_advisory(user_id):
    current_user = get_jwt_identity()
    if current_user['id'] != user_id and current_user['role'] != 'admin':
        return jsonify({'error': 'Unauthorized'}), 403
    
    conn = get_db()
    c = conn.cursor()
    c.execute('''SELECT ca.*, c.name as crop_name, c.hindi_name 
                 FROM crop_advisory ca 
                 JOIN crops c ON ca.crop_id = c.id 
                 WHERE ca.user_id = ? 
                 ORDER BY ca.advisory_date DESC''', (user_id,))
    advisories = [dict(row) for row in c.fetchall()]
    conn.close()
    return jsonify(advisories), 200

@app.route('/api/marketplace/products', methods=['GET'])
def get_products():
    category = request.args.get('category')
    conn = get_db()
    c = conn.cursor()
    
    if category:
        c.execute('''SELECT mp.*, u.username as seller_name, u.location 
                     FROM marketplace_products mp 
                     JOIN users u ON mp.seller_id = u.id 
                     WHERE mp.category = ? 
                     ORDER BY mp.created_at DESC''', (category,))
    else:
        c.execute('''SELECT mp.*, u.username as seller_name, u.location 
                     FROM marketplace_products mp 
                     JOIN users u ON mp.seller_id = u.id 
                     ORDER BY mp.created_at DESC''')
    
    products = [dict(row) for row in c.fetchall()]
    conn.close()
    return jsonify(products), 200

@app.route('/api/marketplace/products', methods=['POST'])
@jwt_required()
def create_product():
    current_user = get_jwt_identity()
    data = request.json
    name = data.get('name')
    category = data.get('category')
    price = data.get('price')
    quantity = data.get('quantity')
    unit = data.get('unit', 'kg')
    description = data.get('description', '')
    location = data.get('location', '')
    
    if not name or not category or not price:
        return jsonify({'error': 'Missing required fields'}), 400
    
    conn = get_db()
    c = conn.cursor()
    c.execute('''INSERT INTO marketplace_products 
                 (seller_id, name, category, description, price, quantity, unit, location) 
                 VALUES (?, ?, ?, ?, ?, ?, ?, ?)''',
              (current_user['id'], name, category, description, price, quantity, unit, location))
    conn.commit()
    product_id = c.lastrowid
    conn.close()
    
    return jsonify({'id': product_id, 'message': 'Product created successfully'}), 201

@app.route('/api/orders', methods=['POST'])
@jwt_required()
def create_order():
    current_user = get_jwt_identity()
    data = request.json
    product_id = data.get('product_id')
    quantity = data.get('quantity')
    
    if not product_id or not quantity:
        return jsonify({'error': 'Missing required fields'}), 400
    
    conn = get_db()
    c = conn.cursor()
    
    # Get product price
    c.execute('SELECT price FROM marketplace_products WHERE id = ?', (product_id,))
    product = c.fetchone()
    if not product:
        conn.close()
        return jsonify({'error': 'Product not found'}), 404
    
    total_price = product['price'] * quantity
    c.execute('''INSERT INTO orders (buyer_id, product_id, quantity, total_price) 
                 VALUES (?, ?, ?, ?)''',
              (current_user['id'], product_id, quantity, total_price))
    conn.commit()
    order_id = c.lastrowid
    conn.close()
    
    return jsonify({'id': order_id, 'message': 'Order created successfully'}), 201

@app.route('/api/orders', methods=['GET'])
@jwt_required()
def get_orders():
    current_user = get_jwt_identity()
    conn = get_db()
    c = conn.cursor()
    c.execute('''SELECT o.*, mp.name as product_name, mp.category 
                 FROM orders o 
                 JOIN marketplace_products mp ON o.product_id = mp.id 
                 WHERE o.buyer_id = ? 
                 ORDER BY o.created_at DESC''', (current_user['id'],))
    orders = [dict(row) for row in c.fetchall()]
    conn.close()
    return jsonify(orders), 200

@app.route('/api/pest-report', methods=['POST'])
@jwt_required()
def create_pest_report():
    current_user = get_jwt_identity()
    data = request.json
    crop_id = data.get('crop_id')
    pest_type = data.get('pest_type', 'Unknown')
    description = data.get('description', '')
    severity = data.get('severity', 'medium')
    treatment = data.get('treatment', 'Consult local agricultural officer')
    
    if not crop_id:
        return jsonify({'error': 'Missing crop_id'}), 400
    
    conn = get_db()
    c = conn.cursor()
    c.execute('''INSERT INTO pest_reports 
                 (user_id, crop_id, pest_type, description, severity, treatment) 
                 VALUES (?, ?, ?, ?, ?, ?)''',
              (current_user['id'], crop_id, pest_type, description, severity, treatment))
    conn.commit()
    report_id = c.lastrowid
    conn.close()
    
    return jsonify({'id': report_id, 'message': 'Pest report created successfully'}), 201

@app.route('/api/weather/<location>', methods=['GET'])
def get_weather(location):
    # Using OpenWeatherMap API (you'll need to set API key)
    api_key = os.environ.get('WEATHER_API_KEY', '')
    
    if not api_key:
        # Return mock data if API key not set
        return jsonify({
            'location': location,
            'temperature': 28,
            'humidity': 65,
            'conditions': 'Partly Cloudy',
            'forecast': 'Good weather for crops'
        }), 200
    
    try:
        url = f'http://api.openweathermap.org/data/2.5/weather?q={location}&appid={api_key}&units=metric'
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            data = response.json()
            return jsonify({
                'location': location,
                'temperature': data['main']['temp'],
                'humidity': data['main']['humidity'],
                'conditions': data['weather'][0]['description'],
                'forecast': 'Weather data from OpenWeatherMap'
            }), 200
    except:
        pass
    
    return jsonify({'error': 'Weather data not available'}), 500

@app.route('/api/community/posts', methods=['GET'])
def get_community_posts():
    category = request.args.get('category')
    conn = get_db()
    c = conn.cursor()
    
    if category:
        c.execute('''SELECT cp.*, u.username as author_name 
                     FROM community_posts cp 
                     JOIN users u ON cp.user_id = u.id 
                     WHERE cp.category = ? 
                     ORDER BY cp.created_at DESC''', (category,))
    else:
        c.execute('''SELECT cp.*, u.username as author_name 
                     FROM community_posts cp 
                     JOIN users u ON cp.user_id = u.id 
                     ORDER BY cp.created_at DESC''')
    
    posts = [dict(row) for row in c.fetchall()]
    conn.close()
    return jsonify(posts), 200

@app.route('/api/community/posts', methods=['POST'])
@jwt_required()
def create_community_post():
    current_user = get_jwt_identity()
    data = request.json
    title = data.get('title')
    content = data.get('content', '')
    category = data.get('category', 'general')
    
    if not title:
        return jsonify({'error': 'Title is required'}), 400
    
    conn = get_db()
    c = conn.cursor()
    c.execute('''INSERT INTO community_posts (user_id, title, content, category) 
                 VALUES (?, ?, ?, ?)''',
              (current_user['id'], title, content, category))
    conn.commit()
    post_id = c.lastrowid
    conn.close()
    
    return jsonify({'id': post_id, 'message': 'Post created successfully'}), 201

if __name__ == '__main__':
    init_db()
    app.run(debug=True, port=5000)

