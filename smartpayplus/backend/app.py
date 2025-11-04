from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import json
import os
from aadhar_data import AADHAR_DB
from fraud_detector import is_fake_url
from categorize_txn import categorize_transaction
from travel_api import get_travel_suggestions
from face_recognition_system import register_face, verify_face

app = Flask(__name__)
CORS(app)

# ---------- LOGIN ----------
@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    aadhar = data.get("aadhar")
    phone = data.get("phone")

    if AADHAR_DB.get(aadhar) == phone:
        return jsonify({"status": "success", "message": "Login successful"})
    else:
        return jsonify({"status": "error", "message": "Invalid Aadhaar or Phone"})


# ---------- FACE REGISTRATION ----------
@app.route("/register_face", methods=["POST"])
def register_face_route():
    image_data = request.files['image']
    user_id = request.form['user_id']
    path = register_face(image_data, user_id)
    return jsonify({"status": "success", "message": "Face registered", "path": path})


# ---------- TRANSACTION ----------
@app.route("/transaction", methods=["POST"])
def transaction():
    data = request.get_json()
    amount = data.get("amount")
    url = data.get("merchant_url")
    user_id = data.get("user_id")

    # Face verification
    face_match = verify_face(user_id)
    if not face_match:
        return jsonify({"status": "error", "message": "Face verification failed"})

    # Fraud detection
    if is_fake_url(url):
        return jsonify({"status": "error", "message": "Transaction blocked - suspicious link detected!"})

    return jsonify({"status": "success", "message": f"₹{amount} paid successfully to {url}"})


# ---------- TRANSACTION HISTORY CATEGORIZATION ----------
@app.route("/categorize", methods=["POST"])
def categorize():
    data = request.get_json()
    transactions = data.get("transactions", [])
    result = categorize_transaction(transactions)
    return jsonify(result)


# ---------- TRAVEL PLANNER ----------
@app.route("/travel", methods=["GET"])
def travel():
    return jsonify(get_travel_suggestions())


if __name__ == "__main__":
    app.run(debug=True)
