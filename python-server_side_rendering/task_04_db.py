from flask import Flask, render_template, request
import json
import csv
import sqlite3
import os

app = Flask(__name__)


def read_json_products():
    """Read and return list of products from products.json"""
    path = os.path.join(os.path.dirname(__file__), 'products.json')
    with open(path, 'r') as f:
        return json.load(f)


def read_csv_products():
    """Read and return list of products from products.csv"""
    path = os.path.join(os.path.dirname(__file__), 'products.csv')
    products = []
    with open(path, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            products.append({
                'id': int(row['id']),
                'name': row['name'],
                'category': row['category'],
                'price': float(row['price'])
            })
    return products


def read_sql_products():
    """Read and return list of products from the SQLite database"""
    path = os.path.join(os.path.dirname(__file__), 'products.db')
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row  # Access columns by name
    cursor = conn.cursor()
    cursor.execute('SELECT id, name, category, price FROM Products')
    rows = cursor.fetchall()
    products = [
        {
            'id': row['id'],
            'name': row['name'],
            'category': row['category'],
            'price': row['price']
        }
        for row in rows
    ]
    conn.close()
    return products


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/about')
def about():
    return render_template('about.html')


@app.route('/contact')
def contact():
    return render_template('contact.html')


@app.route('/products')
def products():
    source = request.args.get('source')
    product_id = request.args.get('id')

    # Validate source
    if source not in ('json', 'csv', 'sql'):
        return render_template('product_display.html', error='Wrong source')

    # Load data from the chosen source
    try:
        if source == 'json':
            products_list = read_json_products()
        elif source == 'csv':
            products_list = read_csv_products()
        else:  # sql
            products_list = read_sql_products()
    except Exception:
        return render_template('product_display.html', error='Error reading data')

    # Filter by id if provided
    if product_id is not None:
        try:
            product_id = int(product_id)
        except ValueError:
            return render_template('product_display.html', error='Product not found')

        filtered = [p for p in products_list if p['id'] == product_id]
        if not filtered:
            return render_template('product_display.html', error='Product not found')
        products_list = filtered

    return render_template('product_display.html', products=products_list, error=None)


if __name__ == '__main__':
    app.run(debug=True, port=5000)
