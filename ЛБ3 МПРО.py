
from flask import Flask, request, jsonify

app = Flask(__name__)
users = {
    "Kabdot": "123123"
}
items = {
    1: {
        "name": "Phone",
        "price": 500,
        "color": "Red"
    },
    2: {
        "name": "Laptop",
        "price": 1000,
        "color": "Black"
    }
}

def auth_check():
    auth = request.authorization
    if auth and auth.username in users:
        if users[auth.username] == auth.password:
            return True
    return False

@app.route('/items', methods=['GET', 'POST'])
def products():
    if not auth_check():
        return jsonify({"message": "Ви не авторизовані"}), 401
    if request.method == 'GET':
        return jsonify(items)
    if request.method == 'POST':
        data = request.get_json()
        new_id = max(items.keys()) + 1
        items[new_id] = {
            "name": data["name"],
            "price": data["price"],
            "color": data["color"]
        }
        return jsonify(items[new_id]), 201
    return None
    
if __name__ == '__main__':
    app.run(debug=True)
