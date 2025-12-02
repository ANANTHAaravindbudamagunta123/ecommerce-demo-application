from flask import Flask, render_template, request, redirect, url_for, session, flash

app = Flask(__name__)
app.secret_key = 'super_secret_key_for_testing'  # In production, use a secure key

# Mock Data
PRODUCTS = [
    {"id": 1, "name": "Neon Cyber Headset", "price": 199.99, "image": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=500&auto=format&fit=crop&q=60&ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxzZWFyY2h8M3x8aGVhZHBob25lc3xlbnwwfHwwfHx8MA%3D%3D", "description": "Immersive sound with neon aesthetics."},
    {"id": 2, "name": "Quantum Mechanical Keyboard", "price": 149.50, "image": "https://images.unsplash.com/photo-1511467687858-23d96c32e4ae?w=500&auto=format&fit=crop&q=60&ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxzZWFyY2h8Mnx8bWVjaGFuaWNhbCUyMGtleWJvYXJkfGVufDB8fDB8fHww", "description": "Tactile feedback from the future."},
    {"id": 3, "name": "Holographic Mouse", "price": 89.00, "image": "https://images.unsplash.com/photo-1527864550417-7fd91fc51a46?w=500&auto=format&fit=crop&q=60&ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxzZWFyY2h8Mnx8Z2FtaW5nJTIwbW91c2V8ZW58MHx8MHx8fDA%3D", "description": "Precision tracking with holographic display."},
    {"id": 4, "name": "Void Walker VR Set", "price": 499.99, "image": "https://images.unsplash.com/photo-1622979135225-d2ba269fb1bd?w=500&auto=format&fit=crop&q=60&ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxzZWFyY2h8Mnx8dnIlMjBoZWFkc2V0fGVufDB8fDB8fHww", "description": "Step into the void."},
    {"id": 5, "name": "Flux Capacitor Power Bank", "price": 59.99, "image": "https://images.unsplash.com/photo-1609592424308-644c462f31f9?w=500&auto=format&fit=crop&q=60&ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxzZWFyY2h8Mnx8cG93ZXIlMjBiYW5rfGVufDB8fDB8fHww", "description": "1.21 Gigawatts in your pocket."},
    {"id": 6, "name": "Neural Link Smartwatch", "price": 299.00, "image": "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=500&auto=format&fit=crop&q=60&ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxzZWFyY2h8Mnx8c21hcnQlMjB3YXRjaHxlbnwwfHwwfHx8MA%3D%3D", "description": "Connect your mind to the grid."}
]

@app.route('/')
def index():
    if 'user' in session:
        return redirect(url_for('products'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if username == 'admin' and password == 'password123':
            session['user'] = username
            return redirect(url_for('products'))
        else:
            flash('Invalid credentials! Try admin/password123')
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.pop('user', None)
    session.pop('cart', None)
    return redirect(url_for('login'))

@app.route('/products')
def products():
    if 'user' not in session:
        return redirect(url_for('login'))
    return render_template('products.html', products=PRODUCTS)

@app.route('/add_to_cart/<int:product_id>')
def add_to_cart(product_id):
    if 'user' not in session:
        return redirect(url_for('login'))
    
    if 'cart' not in session:
        session['cart'] = []
    
    product = next((p for p in PRODUCTS if p['id'] == product_id), None)
    if product:
        # We need to re-assign the list to modify the session
        cart = session['cart']
        cart.append(product)
        session['cart'] = cart
        flash(f'{product["name"]} added to cart!')
    
    return redirect(url_for('products'))

@app.route('/cart')
def cart():
    if 'user' not in session:
        return redirect(url_for('login'))
    
    cart_items = session.get('cart', [])
    total_price = sum(item['price'] for item in cart_items)
    return render_template('cart.html', cart=cart_items, total=total_price)

@app.route('/checkout', methods=['GET', 'POST'])
def checkout():
    if 'user' not in session:
        return redirect(url_for('login'))
    
    cart_items = session.get('cart', [])
    if not cart_items:
        flash("Your cart is empty!")
        return redirect(url_for('products'))

    if request.method == 'POST':
        # In a real app, we would process the order here
        session.pop('cart', None) # Clear cart
        return redirect(url_for('order_confirmation'))
        
    total_price = sum(item['price'] for item in cart_items)
    return render_template('checkout.html', total=total_price)

@app.route('/order_confirmation')
def order_confirmation():
    if 'user' not in session:
        return redirect(url_for('login'))
    return render_template('order_confirmation.html')

if __name__ == '__main__':
    app.run(debug=True)
