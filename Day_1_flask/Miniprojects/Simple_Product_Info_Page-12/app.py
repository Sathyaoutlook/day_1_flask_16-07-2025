from flask import Flask

app = Flask(__name__)


products = {
    1: {"name": "Laptop", "price": 65000, "stock": "In Stock"},
    2: {"name": "Headphones", "price": 1500, "stock": "Out of Stock"},
    3: {"name": "Keyboard", "price": 1200, "stock": "In Stock"}
}

@app.route('/')
def home():
    return "<h3>Welcome to Product Info Page!</h3><p>Visit /products or /product/&lt;id&gt;</p>"

@app.route('/product/<int:pid>')
def product_detail(pid):
    print(f"Accessed: /product/{pid}")
    product = products.get(pid)
    if product:
        return f"""
        <h2>Product ID: {pid}</h2>
        <ul>
            <li>Name: {product['name']}</li>
            <li>Price: ₹{product['price']}</li>
            <li>Status: {product['stock']}</li>
        </ul>
        """
    else:
        return f"<h3>No product found with ID {pid}</h3>"

@app.route('/products')
def all_products():
    print("Accessed: /products")
    table = "<h2>All Products</h2><table border='1' cellpadding='5'><tr><th>ID</th><th>Name</th></tr>"
    for pid, pdata in products.items():
        table += f"<tr><td>{pid}</td><td>{pdata['name']}</td></tr>"
    table += "</table>"
    return table

if __name__ == '__main__':
    app.run(debug=True)
