
from flask import Flask, request, jsonify

app = Flask(__name__)

# Store users in memory
users = [
    {"id": 1, "name": "Vighnesh", "email": "vighnesh@example.com"},
    {"id": 2, "name": "Rahul", "email": "rahul@example.com"}
]

# GET - Retrieve all users
@app.route("/users", methods=["GET"])
def get_users():
    return jsonify(users), 200

# POST - Add a new user
@app.route("/users", methods=["POST"])
def add_user():
    data = request.get_json()

    if not data or "name" not in data or "email" not in data:
        return jsonify({"error": "Name and email are required"}), 400

    new_id = max((user["id"] for user in users), default=0) + 1

    new_user = {
        "id": new_id,
        "name": data["name"],
        "email": data["email"]
    }

    users.append(new_user)

    return jsonify(new_user), 201

# PUT - Update an existing user
@app.route("/users/<int:user_id>", methods=["PUT"])
def update_user(user_id):
    data = request.get_json()

    if not data:
        return jsonify({"error": "Request body is required"}), 400

    for user in users:
        if user["id"] == user_id:
            user["name"] = data.get("name", user["name"])
            user["email"] = data.get("email", user["email"])
            return jsonify(user), 200

    return jsonify({"error": "User not found"}), 404

# DELETE - Delete a user
@app.route("/users/<int:user_id>", methods=["DELETE"])
def delete_user(user_id):
    for user in users:
        if user["id"] == user_id:
            users.remove(user)
            return jsonify({"message": "User deleted successfully"}), 200

    return jsonify({"error": "User not found"}), 404

if __name__ == "__main__":
    app.run(debug=True)