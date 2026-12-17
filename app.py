
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

products = [
    {"id": 1, "name": "Rice", "price": 60, "category": "Grains", "description": "Quality everyday rice."},
    {"id": 2, "name": "Milk", "price": 30, "category": "Dairy", "description": "Fresh dairy milk."},
    {"id": 3, "name": "Bread", "price": 40, "category": "Bakery", "description": "Soft and fresh bread."},
    {"id": 4, "name": "Apples", "price": 100, "category": "Fruits", "description": "Fresh and juicy apples."},
    {"id": 5, "name": "Tomatoes", "price": 35, "category": "Vegetables", "description": "Fresh red tomatoes."},
    {"id": 6, "name": "Potatoes", "price": 25, "category": "Vegetables", "description": "Fresh potatoes."},
    {"id": 7, "name": "Bananas", "price": 50, "category": "Fruits", "description": "Sweet ripe bananas."},
    {"id": 8, "name": "Eggs", "price": 70, "category": "Dairy", "description": "Fresh eggs."}
]

@app.route("/")
def home():
    return render_template("index.html", products=products)


@app.route("/product/<int:product_id>")
def product(product_id):
    selected_product = next(
        (p for p in products if p["id"] == product_id), None
    )

    if selected_product is None:
        return "Product not found", 404

    return render_template("product.html", product=selected_product)


@app.route("/checkout", methods=["GET", "POST"])
def checkout():
    product_id = request.args.get("product_id", type=int)

    selected_product = next(
        (p for p in products if p["id"] == product_id), None
    )

    if selected_product is None:
        return "Product not found", 404

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        address = request.form.get("address", "").strip()
        quantity = request.form.get("quantity", type=int)

        if not name or not address or not quantity or quantity < 1:
            return "Please enter valid order details.", 400

        total = selected_product["price"] * quantity

        return render_template(
            "confirmation.html",
            product=selected_product,
            name=name,
            address=address,
            quantity=quantity,
            total=total
        )

    return render_template("checkout.html", product=selected_product)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
