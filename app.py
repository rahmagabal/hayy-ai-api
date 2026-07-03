from flask import Flask, jsonify
from pymongo import MongoClient
import os
app = Flask(__name__)

# MongoDB Atlas Connection
uri = "mongodb+srv://Backend:yuk1ox5VUQShdxpb@cluster0.my0c8bd.mongodb.net/?authSource=admin"

client = MongoClient(uri)

# Database
db = client["GraduationProjectDb"]

# Collection
collection = db["RecommendedItems"]


# -----------------------------
# Home
# -----------------------------
@app.route("/")
def home():
    return jsonify({
        "message": "Hayy Recommendation API is running",
        "status": "success"
    })


# -----------------------------
# Health Check
# -----------------------------
@app.route("/health")
def health():
    try:
        client.admin.command("ping")
        return jsonify({
            "status": "MongoDB Connected"
        })
    except Exception as e:
        return jsonify({
            "status": "Failed",
            "error": str(e)
        })


# -----------------------------
# Get Recommendations By UserId
# -----------------------------
@app.route("/recommendations/<user_id>", methods=["GET"])
def get_recommendations(user_id):

    recommendations = list(
        collection.find(
            {"UserId": user_id},
            {
                "_id": 0,
                "UserId": 1,
                "PlaceId": 1,
                "Score": 1
            }
        ).sort("Score", -1)
    )

    if len(recommendations) == 0:
        return jsonify({
            "message": "No recommendations found",
            "UserId": user_id,
            "count": 0,
            "data": []
        })

    return jsonify({
        "UserId": user_id,
        "count": len(recommendations),
        "data": recommendations
    })


# -----------------------------
# Run API
# -----------------------------
if __name__ == "__main__":

 app.run(
    host="0.0.0.0",
    port=int(os.environ.get("PORT", 7860)),
    debug=False
)