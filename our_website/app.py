import qrcode
import os
import io
from flask import Flask, render_template,url_for, request, redirect,flash,session,jsonify,send_file

app = Flask(__name__)
app.secret_key='your_secret_key'

@app.route('/')
def ourwebsite():
    products = [
        {"name": "Organic Olive Oil", "price": 658, "image": 'olive_oil.jpg',"category":"Others"},
        {"name": "Hydrophonic Tomatoes", "price": 150, "image": 'hydroponic_tomatoes.jpg',"category":"Vegetables"},
        {"name": "Instant Coffee", "price": 180, "image": 'instant_coffee.jpg',"category":"Others"},
        {"name": "Spinach", "price": 60, "image": 'spinach.jpg',"category":"Vegetables"},
        {"name": "Organic Butter", "price": 100, "image":'organic_butter.jpg',"category":"Others"},
        {"name": "Cheddar Cheese", "price": 250, "image":'Cheddar_Cheese.jpg',"category":"Others"},
        {"name": "Beetroot", "price": 99, "image": 'Beetroot.jpg',"category":"Vegetables"},
        {"name": "Blueberries", "price": 250, "image": 'blueberries.jpg',"category":"Fruits"},
    ]
    return render_template('ourwebsite.html', products=products)

@app.route('/submit_signup', methods=['POST'])
def submit_signup():
    name = request.form.get('name')
    age = request.form.get('age')
    gender = request.form.get('gender')
    phone = request.form.get('phone')
    email = request.form.get('email')
    print("New signup:")
    print(f"Name: {name}, Age: {age}, Gender: {gender}, Phone: {phone}, Email: {email}")

    return redirect('/')
   
@app.route('/shop')
def shop():
    selected_categories = request.args.getlist("category")
    products = [
        {'id':1,"title": "Olive Oil", "price": 658, "image": url_for('static', filename='olive_oil.jpg'), "category":"Snacks & Staples"
        ,"description":"Pure extra virgin olive oil. Great for salads, cooking, and skincare"},

        {'id':2,"title": "Hydroponic Tomatoes", "price": 150, "image": url_for('static', filename='hydroponic_tomatoes.jpg')
        ,"category":"Vegetables & Greens","description":"Fresh nutrient-rich tomatoes growth without soil using hydroponic methods."},

        {'id':3,"title": "Instant Coffee", "price": 180, "image": url_for('static', filename='instant_coffee.jpg'),  "category":"Beverages & Spreads"
        ,"description":"Rich and aromatic instant coffee for a quick energy boost anytime"},

        {'id':4,"title": "Spinach", "price": 60 , "image": url_for('static', filename='spinach.jpg'), "category":"Vegetables & Greens","description":"Fresh green spinach leaves rich in iron and fiber."},

        {'id':5,"title": "Organic Butter", "price": 100, "image": url_for('static', filename='organic_butter.jpg'), "category":"Dairy & Butter","description":"Creamy, rich butter made from organic milk."},

        {'id':6,"title": "Cheddar Cheese", "price": 250, "image": url_for('static', filename='cheddar_cheese.jpg'),"category" : "Dairy & Butter","description":"Sharp and tangy cheddar cheese, ideal for snacks and cooking."},

        {'id':7,"title": "Beetroot", "price": 99, "image": url_for('static', filename='beetroot.jpg'), "category":"Vegetables & Greens" ,"description":"Rich in iron and folate. Great for juicing , salads, and boosting."},

        {'id':8,"title": "Blueberries", "price": 250, "image": url_for('static', filename='blueberries.jpg'),"category":"Fruits", "description":"Antioxidant-rich fresh blueberries for snacking or baking."},

        {'id':9,"title": "Black Salt", "price": 80, "image": url_for('static', filename='black_salt.jpg'),"category":"Spices and Condiments","description":"Earthy and tangy salt used in Indian chaat and drinks."},

        {'id':10,"title": "White Salt", "price": 70, "image": url_for('static', filename='white_salt.jpg'),"category":"Spices and Condiments","description":"Pure, refined salt for everyday cooking needs."},

        {'id':11,"title": "Red Chilli Powder", "price": 65, "image": url_for('static', filename='red_chilli_powder.jpg'),"category":"Spices and Condiments","description":"Fiery red chilli powder for a spicy kick."},

        {'id':12,"title": "Black pepper", "price": 65, "image": url_for('static', filename='black_pepper.jpg'),"category":"Spices and Condiments","description":"Whole black pepper with a sharp and pungent aroma."},

        {'id':13,"title": "Cardmom(Elaichi)", "price": 85, "image": url_for('static', filename='cardmom(Elaichi).jpg'),"category":"Spices and Condiments","description":"Sweet and aromatic pods for desserts and tea."},

        {'id':14,"title": "Turmeric(Haldi)", "price": 60, "image": url_for('static', filename='turmeric(Haldi).jpg'),"category":"Spices and Condiments","description":"Bright yellow spice with powerful anti-inflammatory properties."},


        {'id':15,"title": "Asafoetida(Hing)", "price": 200, "image": url_for('static', filename='Asafoetida(Hing).jpg'),"category":"Spices and Condiments","description":"Strong aromatic spice, essential for Indian dals and tadkas."},

        {'id':16,"title": "Butter ", "price": 45, "image": url_for('static', filename='Butter.jpg'),"category":"Dairy & Butter","description":"Smooth and delicious table butter for daily use."},

        {'id':17,"title": "Garlic", "price": 50, "image": url_for('static', filename='Garlic.jpg'),"category":"Vegetables & Greens","description":"Aromatic garlic bulbs."},

        {'id':18,"title": "Maggie", "price": 25, "image": url_for('static', filename='Maggie.jpg'),"category":"Snacks & Staples","description":"Popular instant noodles with a classic masala flavor."},

        {'id':19,"title": "Pasta", "price": 255, "image": url_for('static', filename='Pasta.jpg'),"category":"Snacks & Staples","description":"Durum wheat pasta perfect for Italian-style meals."},

        {'id':20,"title": "Sphagetti", "price": 300, "image": url_for('static', filename='Sphagetti.jpg'),"category":"Snacks & Staples","description":"Long, thin pasta ideal for traditional and creamy sauces."},

        {'id':21,"title": "Sugar ", "price": 90, "image": url_for('static', filename='Sugar.jpg'),"category":"Spices and Condiments","description":"Fine granulated sugar for cooking, baking, and sweetening beverages."},

        {'id':22,"title": "Pomegranate(Anaar)", "price": 150, "image": url_for('static',filename ='Pomegranate(Anaar).jpg'),
        "category":"Fruits","description":"Juicy and antioxidant-rich pomegranate seeds."},

        {'id':23,"title": "Watermelon", "price": 160, "image": url_for('static', filename='Watermelon.jpg'),"category":"Fruits","description":"Refreshing summer fruit loaded with hydration and vitamins."},

        {'id':24,"title": "Muskmelon", "price": 130, "image": url_for('static', filename='Muskmelon.jpg'),"category":"Fruits","description":"Sweet and fragrant melon with high water content."},

        {'id':25,"title": "Mangoes", "price": 160, "image": url_for('static', filename='Mangoes.jpg'),"category":"Fruits","description":"Juicy and delicious mangoes—King of Fruits!"},

        {'id':26,"title": "Strawberries", "price": 75, "image": url_for('static', filename='Strawberries.jpg'),"category":"Fruits","description":"Sweet and tangy strawberries packed with vitamin C."},

        {'id':27,"title": "Grapes", "price": 120, "image": url_for('static', filename='Grapes.jpg'),"category":"Fruits","description":"Fresh and juicy seedless grapes, perfect for snacking."},

        {'id':28,"title": "Rajma", "price": 150, "image": url_for('static', filename='Rajma.jpg'),"category":"Pulses & Grains","description":"Soft and flavorful kidney beans, perfect for rajma chawal."},

        {'id':29,"title": "Urad Dal", "price": 100, "image": url_for('static', filename='Urad_Dal.jpg'),"category":"Pulses & Grains","description":"Creamy white lentils used in dals and South Indian dishes."},

        {'id':30,"title": "Chana Dal", "price": 90, "image": url_for('static', filename='Chana_Dal.jpg'),"category":"Pulses & Grains","description":"Split chickpeas, rich in protein and flavor."},

        {'id':31,"title": "Kabuli chana", "price": 60, "image": url_for('static', filename='Kabuli_chana.jpg'),"category":"Pulses & Grains","description":"White chickpeas ideal for chole and hummus."},

        {'id':32,"title": "Toor Dal", "price": 40, "image": url_for('static', filename='Toor_Dal.jpg'),"category":"Pulses & Grains","description":"Staple yellow lentils for daily Indian meals."},

        {'id':33,"title": "Kala Chana", "price": 35, "image": url_for('static', filename='Kala_Chana.jpg'),"category":"Pulses & Grains","description":"Brown chickpeas high in protein and fiber."},

        {'id':34,"title": "Carrots", "price": 30, "image": url_for('static', filename='Carrots.jpg'),"category":"Vegetables & Greens","description":"Crunchy carrots full of beta-carotene and nutrients."},

        {'id':35,"title": "Cabbage", "price": 50, "image": url_for('static', filename='Cabbage.jpg'),"category":"Vegetables & Greens","description":""},

        {'id':36,"title": "Green Capsicum", "price": 50, "image": url_for('static', filename='Green_Capsicum.jpg'),"category":"Vegetables & Greens","description":"bell peppers great for stir-fries and salads."},

        {'id':37,"title": "Yellow Capsicum", "price": 130, "image": url_for('static', filename='Yellow_Capsicum.jpg'),"category":"Vegetables & Greens","description":"bell peppers great for stir-fries and salads."},

        {'id':38,"title": "Cauliflower", "price": 75, "image": url_for('static', filename='Cauliflower.jpg'),"category":"Vegetables & Greens","description":"Fresh cauliflower florets, perfect for curries and roasting."},

        {'id':39,"title": "Button Mushroom", "price": 50, "image": url_for('static', filename='Button_Mushroom.jpg'),"category":"Vegetables & Greens","description":"Soft and earthy mushrooms rich in protein and flavor."},

        {'id':40,"title": "Onions", "price": 90, "image": url_for('static', filename='Onions.jpg'),"category":"Vegetables & Greens","description":"Fresh and aromatic onions essential in every kitchen."},

        {'id':41,"title": "Dry Dates", "price": 140, "image": url_for('static', filename='Dry_Dates.jpg'),"category":"Fruits","description":"Naturally sweet dates, rich in fiber and energy."},

        {'id':42,"title": "Jaggery", "price": 95, "image": url_for('static', filename='Jaggery.jpg'),"category":"Snacks & Staples","description":"Unrefined traditional sugar made from sugarcane juice."},

        {'id':43,"title": "Potatoes", "price": 90, "image": url_for('static', filename='Potatoes.WEBP'),"category":"Vegetables & Greens","description":"Versatile starchy potatoes, perfect for fries, mash, and more."},

        {'id':44,"title": "Bananas", "price": 50, "image": url_for('static', filename='Bananas.JPEG'),"category":"Fruits","description":"Ripe bananas rich in potassium and energy."},

        {'id':45,"title": "Tea Powder", "price": 180, "image": url_for('static', filename='Tea_Powder.jpg'),"category":"Beverages & Spreads","description":"Premium blend of tea leaves for a refreshing and energizing brew."},

        {'id':46,"title": "Bun", "price": 30, "image": url_for('static', filename='Bun.jpg'),"category":"Snacks & Staples","description":"Soft and fluffy buns for burgers, snacks, or breakfast."},

        {'id':47,"title": "Pickle", "price": 90, "image": url_for('static', filename='Pickle.WEBP'),"category":"Spices and Condiments","description":"Tangy and spicy Indian-style pickles made with traditional methods."},

        {'id':48,"title": "Jam", "price": 120, "image": url_for('static', filename='Jam.JPEG'),"category":"Beverages & Spreads","description":"Fruity, sweet jam made from ripe fruits. Great for bread and snacks."},

        {'id':49,"title": "Bread", "price": 40, "image": url_for('static', filename='Bread.JPEG'),"category":"Snacks & Staples","description":"Freshly baked soft bread, perfect for sandwiches and toasts."},

        {'id':50,"title": "Peri Peri", "price": 200, "image": url_for('static', filename='Peri_Peri.JPEG'),"category":"Spices and Condiments","description":"Spicy and zesty peri peri seasoning blend for snacks and grills"},

        {'id':51,"title": "Wheat", "price": 1500, "image": url_for('static', filename='Wheat.jpg'),"category":"Pulses & Grains","description":"Whole wheat grains for grinding into fresh, healthy flour."},

        {'id':52,"title": "Basmati Rice", "price": 2000, "image": url_for('static', filename='basmati_rice.jpg'),"category":"Pulses & Grains","description":"Long-grain aromatic rice, perfect for biryanis and pulao."},
    ]

    if selected_categories:
        filtered_products = [p for p in products if p.get("category") in selected_categories]
    else:
        filtered_products = products
    return render_template('shop.html', products=filtered_products, selected_categories=selected_categories)
    
@app.route('/about')
def oaboutus():
    return render_template('oaboutus.html')

@app.route('/contact')
def ocontactwe():
    return render_template('ocontactwe.html')

@app.route('/contact_submit', methods=['POST'])
def contact_submit():
    name = request.form.get('name')
    email = request.form.get('email')
    subject = request.form.get('subject')
    message = request.form.get('message')

    # You can log or save the data
    print(f"New contact form submission:\nName: {name}\nEmail: {email}\nSubject: {subject}\nMessage: {message}")

    flash("your message has been sent successfully!")
    return redirect(url_for('ocontactwe'))

@app.route('/add_to_cart', methods=['POST'])
def add_to_cart():
    title = request.form['title']
    price = float(request.form['price'])

    cart = session.get('cart', [])
    cart.append({'title': title, 'price': price})
    session['cart'] = cart  # Re-assign to session
    session.modified = True

    return redirect(url_for('ocart'))

@app.route('/ocart', methods=['GET', 'POST'])
def ocart():
    if 'cart' not in session:
        session['cart'] = []

    if request.method == 'POST':
        try:
            price_str = request.form.get('product_price', '').strip()
            price = float(price_str) if price_str else 0.0

            product = {
                'id': request.form.get('product_id', ''),
                'title': request.form.get('product_title', ''),
                'price': price,
                'image': request.form.get('product_image', ''),
                'quantity': 1
            }
            session['cart'].append(product)
            session.modified = True
        except Exception as e:
            print("Error adding product to cart:", repr(e))
   
    for product in session['cart']:
       if 'quantity' not in product:
           product['quantity'] = 5  # or default quantity you want

    # Convert all prices in session['cart'] to float before rendering:
    for product in session['cart']:
        try:
            product['price'] = float(product['price'])
        except (ValueError, TypeError):
            product['price'] = 0.0

    total = sum(product['price'] * product.get('quantity',1) for product in session['cart'])
    print("Cart contents:",session.get('cart',[]))
    return render_template('ocart.html', cart=session['cart'],total=total)

@app.route('/remove_from_cart/<product_id>')
def remove_from_cart(product_id):
    if 'cart' in session:
        session['cart'] = [product for product in session['cart'] if product['id'] != product_id]
        session.modified = True
    return redirect(url_for('ocart'))

@app.route('/clear_cart')
def clear_cart():
    session.pop('cart', None)
    return redirect(url_for('ocart'))

@app.route('/checkout', methods=['GET', 'POST'])
def checkout():
    if request.method == 'POST':
        form = request.form
        form_data = {
            'first_name': form.get('first_name'),
            'last_name': form.get('last_name'),
            'address': form.get('address'),
            'pincode': form.get('pincode'),
            'state': form.get('state'),
            'city': form.get('city')
        }
        session['form_data'] = form_data
        return redirect(url_for('payment'))
    else:
        return render_template('checkout.html')

@app.route('/payment')
def payment():
    data = session.get('form_data')
    if not data:
        return redirect(url_for('home'))

    # Real UPI payment data (replace with your actual UPI ID and amount)
    upi_id = "sanjanas1602@oksbi"
    name = f"{data['first_name']} {data['last_name']}"
    amount = "100"  # Set dynamically if needed
    note = "NatureMart Order Payment"

    upi_link = f"upi://pay?pa={upi_id}&pn={name}&tn={note}&am={amount}&cu=INR"

    # Create QR code for UPI
    img = qrcode.make(upi_link)
    qr_path = os.path.join('static', 'qr.png')
    img.save(qr_path)

    return render_template('payment.html', data=data)
@app.route('/thankyou')
def thankyou():
    return render_template('thankyou.html')

if __name__ == '__main__':
    app.run(host="0.0.0.0",port=8000,debug=True)