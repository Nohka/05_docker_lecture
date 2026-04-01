from flask import Flask, request, jsonify, send_file, send_from_directory
from pymongo import MongoClient
import os

app = Flask(__name__)

MONGO_URL = "mongodb://admin:password@localhost:27018/?authSource=admin"
DATABASE_NAME = "my-db"


def get_db():
    print("Connecting to:", MONGO_URL)
    client = MongoClient(MONGO_URL)
    return client[DATABASE_NAME], client


@app.route("/")
def index():
    return send_from_directory(".", "index.html")


@app.route("/profile-picture")
def profile_picture():
    return send_file(
        os.path.join(os.path.dirname(__file__), "images/p1.png"), mimetype="image/png"
    )


@app.route("/get-profile")
def get_profile():
    db, client = get_db()
    try:
        result = db["users"].find_one({"userid": 1}, {"_id": 0})
        return jsonify(result if result else {})
    finally:
        client.close()


@app.route("/update-profile", methods=["POST"])
def update_profile():
    user_obj = request.get_json()
    user_obj["userid"] = 1

    db, client = get_db()
    try:
        db["users"].update_one({"userid": 1}, {"$set": user_obj}, upsert=True)
        return jsonify(user_obj)
    finally:
        client.close()


if __name__ == "__main__":
    app.run(port=3000, debug=True)
