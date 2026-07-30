import os

# Update menu.html
menu_html = '''<!DOCTYPE html>
<html>
<head>
    <title>Food Menu - DSouth Cafe</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Arial', sans-serif;
            background: #f5f5f5;
            min-height: 100vh;
            padding: 20px;
        }

        .container {
            max-width: 1000px;
            margin: 30px auto;
        }

        h1 {
            color: #ff6600;
            margin-bottom: 30px;
            text-align: center;
        }

        .menu-grid {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }

        .menu-card {
            background: white;
            border-radius: 8px;
            overflow: hidden;
            box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
            transition: transform 0.3s;
        }

        .menu-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.15);
        }

        .menu-card-image {
            width: 100%;
            height: 200px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 48px;
        }

        .menu-card-content {
            padding: 15px;
        }

        .menu-card-name {
            font-size: 18px;
            font-weight: 600;
            color: #333;
            margin-bottom: 8px;
        }

        .menu-card-description {
            font-size: 13px;
            color: #666;
            margin-bottom: 12px;
        }

        .menu-card-price {
            font-size: 16px;
            color: #ff6600;
            font-weight: bold;
            margin-bottom: 12px;
        }

        .quantity-section {
            display: flex;
            gap: 10px;
            align-items: center;
        }

        .qty-input {
            width: 70px;
            padding: 8px;
            border: 1px solid #ddd;
            border-radius: 5px;
            text-align: center;
        }

        .btn-order {
            flex: 1;
            padding: 10px;
            background: #ff6600;
            color: white;
            border: none;
            border-radius: 5px;
            cursor: pointer;
            font-weight: 600;
        }

        .btn-order:hover {
            background: #ff8c00;
        }

        .footer-buttons {
            text-align: center;
            margin-top: 20px;
        }

        .footer-buttons a {
            padding: 12px 30px;
            background: #ddd;
            color: #333;
            text-decoration: none;
            border-radius: 5px;
            margin: 0 10px;
            display: inline-block;
        }
    </style>
</head>
<body>
<div class="container">
    <h1>Delicious South Indian Food Menu</h1>

    <div class="menu-grid">
        {% for food in foods %}
        <div class="menu-card">
            <div class="menu-card-image">🍛</div>
            <div class="menu-card-content">
                <div class="menu-card-name">{{ food.food_name }}</div>
                <div class="menu-card-description">{{ food.category }} Delicacy</div>
                <div class="menu-card-price">Rs. {{ food.price }}</div>
                <div class="quantity-section">
                    <input type="number" id="qty-{{ food.id }}" class="qty-input" value="1" min="1" max="10">
                    <button class="btn-order" onclick="orderNow({{ food.id }}, '{{ food.food_name }}', {{ food.price }})">Order Now</button>
                </div>
            </div>
        </div>
        {% endfor %}
    </div>

    <div class="footer-buttons">
        <a href="{% url 'dashboard' %}">Back to Dashboard</a>
    </div>
</div>

<script>
function orderNow(foodId, foodName, price) {
    const quantity = document.getElementById('qty-' + foodId).value || 1;
    const totalPrice = (parseInt(quantity) * parseFloat(price)).toFixed(2);
    
    sessionStorage.setItem('order_food_id', foodId);
    sessionStorage.setItem('order_food_name', foodName);
    sessionStorage.setItem('order_quantity', quantity);
    sessionStorage.setItem('order_total', totalPrice);
    
    window.location.href = '{% url "checkout" %}';
}
</script>
</body>
</html>'''

checkout_html = '''<!DOCTYPE html>
<html>
<head>
    <title>Checkout - DSouth Cafe</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Arial', sans-serif;
            background: #f5f5f5;
            min-height: 100vh;
            padding: 20px;
        }

        .container {
            max-width: 600px;
            margin: 30px auto;
            background: white;
            padding: 40px;
            border-radius: 12px;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
        }

        h1 {
            color: #ff6600;
            margin-bottom: 30px;
            text-align: center;
        }

        .form-group {
            margin-bottom: 20px;
        }

        label {
            display: block;
            margin-bottom: 8px;
            color: #444;
            font-weight: 600;
        }

        input, textarea {
            width: 100%;
            padding: 12px;
            border: 1px solid #ddd;
            border-radius: 5px;
            font-size: 15px;
        }

        input:focus, textarea:focus {
            outline: none;
            border-color: #ff6600;
        }

        .order-summary {
            background: #f9f9f9;
            padding: 20px;
            border-radius: 8px;
            margin-bottom: 30px;
        }

        .summary-item {
            display: flex;
            justify-content: space-between;
            margin-bottom: 10px;
        }

        .summary-total {
            display: flex;
            justify-content: space-between;
            margin-top: 15px;
            padding-top: 15px;
            border-top: 2px solid #ddd;
            font-size: 18px;
            font-weight: bold;
            color: #ff6600;
        }

        .payment-info {
            background: #e6f7e6;
            border-left: 4px solid #4CAF50;
            padding: 15px;
            border-radius: 5px;
            margin-bottom: 20px;
            color: #1b5e20;
        }

        .buttons {
            display: flex;
            gap: 10px;
            margin-top: 30px;
        }

        button, a {
            flex: 1;
            padding: 12px;
            border: none;
            border-radius: 5px;
            cursor: pointer;
            font-size: 15px;
            font-weight: 600;
            text-decoration: none;
            text-align: center;
        }

        .btn-place {
            background: #ff6600;
            color: white;
        }

        .btn-place:hover {
            background: #ff8c00;
        }

        .btn-cancel {
            background: #ddd;
            color: #333;
        }
    </style>
</head>
<body>
<div class="container">
    <h1>Order Checkout</h1>

    <div class="order-summary" id="summary">
        <h3 style="margin-bottom: 15px;">Order Details</h3>
        <div class="summary-item">
            <span id="item-name">Food Item</span>
            <span id="item-qty">Qty: 1</span>
        </div>
        <div class="summary-item">
            <span>Price per item</span>
            <span id="item-price">Rs. 0</span>
        </div>
        <div class="summary-total">
            <span>Total Amount</span>
            <span id="total-amount">Rs. 0</span>
        </div>
    </div>

    <div class="payment-info">
        <strong>Payment Method:</strong> Cash on Delivery (COD) - Pay at your doorstep
    </div>

    <form method="POST" id="checkout-form">
        {% csrf_token %}
        
        <h3 style="margin-bottom: 15px; margin-top: 30px;">Delivery Address</h3>

        <div class="form-group">
            <label for="address">Full Address</label>
            <textarea id="address" name="address" rows="3" placeholder="Enter your delivery address" required></textarea>
        </div>

        <div class="form-group">
            <label for="phone">Phone Number</label>
            <input id="phone" type="tel" name="phone" placeholder="Enter your phone number" maxlength="10" required>
        </div>

        <input type="hidden" id="food-id" name="food_id">
        <input type="hidden" id="food-name" name="food_name">
        <input type="hidden" id="quantity" name="quantity">
        <input type="hidden" id="total" name="total">

        <div class="buttons">
            <button type="submit" class="btn-place">Place Order (COD)</button>
            <a href="{% url 'menu' %}" class="btn-cancel">Cancel</a>
        </div>
    </form>
</div>

<script>
window.onload = function() {
    const foodId = sessionStorage.getItem('order_food_id');
    const foodName = sessionStorage.getItem('order_food_name');
    const quantity = sessionStorage.getItem('order_quantity');
    const total = sessionStorage.getItem('order_total');
    const price = parseFloat(total) / parseInt(quantity);

    document.getElementById('item-name').textContent = foodName || 'Food Item';
    document.getElementById('item-qty').textContent = 'Qty: ' + (quantity || 1);
    document.getElementById('item-price').textContent = 'Rs. ' + price.toFixed(2);
    document.getElementById('total-amount').textContent = 'Rs. ' + (total || 0);

    document.getElementById('food-id').value = foodId;
    document.getElementById('food-name').value = foodName;
    document.getElementById('quantity').value = quantity;
    document.getElementById('total').value = total;
};

document.getElementById('checkout-form').addEventListener('submit', function(e) {
    e.preventDefault();
    
    const fd = new FormData(this);
    fetch('{% url "place_order" %}', {
        method: 'POST',
        body: fd
    })
    .then(r => r.json())
    .then(data => {
        if (data.success) {
            sessionStorage.clear();
            window.location.href = '{% url "orders" %}?msg=Order+placed+successfully';
        } else {
            alert('Error: ' + data.error);
        }
    })
    .catch(err => alert('Error placing order: ' + err));
});
</script>
</body>
</html>'''

# Write files
with open('cafe_management/cafe/templates/menu.html', 'w', encoding='utf-8') as f:
    f.write(menu_html)

with open('cafe_management/cafe/templates/checkout.html', 'w', encoding='utf-8') as f:
    f.write(checkout_html)

print('✓ Menu template updated')
print('✓ Checkout template updated')
