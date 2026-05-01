from flask import Flask, render_template, request, jsonify
import os

app = Flask(__name__)

orders = []  # temporary storage

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/order", methods=["POST"])
def place_order():
    data = request.get_json()

    order = {
        "name": data.get("name"),
        "product": data.get("product"),
        "quantity": data.get("quantity"),
        "address": data.get("address")
    }

    orders.append(order)
    return jsonify({"message": "Order placed successfully!"})

@app.route("/orders", methods=["GET"])
def get_orders():
    return jsonify(orders)

# 👇 IMPORTANT for Render deployment
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)