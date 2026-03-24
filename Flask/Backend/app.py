from flask import Flask, request, jsonify
from dotenv import load_dotenv
import os
import pymongo

load_dotenv()  # Load environment variables from .env file

MONGO_URI = os.getenv("MONGO_URI")  # Get the MongoDB URI from environment variables

client = pymongo.MongoClient(MONGO_URI)  # Create a new client and connect to the server

db = client["test"]  # Access the database
collection = db["test_collection"]  # Access the collection

app = Flask(__name__)

@app.route("/submit", methods=["POST"])
def submit():
    form_data = dict(request.json)  # Get the form data from the request and convert it to a dictionary
    collection.insert_one(form_data)  # Insert the form data into the MongoDB collection
    return "Data submitted successfully!"

@app.route("/view")
def view():
    data = collection.find()

    data = list(data)  # Convert the cursor to a list to return it as a response

    for item in data:
        print(item)  # Print each item in the data for debugging purposes

        del item["_id"]  # Remove the ObjectId from the data for cleaner output
    
    data = {"data": data}
    
    return jsonify(data)

if __name__ == "__main__":
    app.run(host="0.0.0.0",port=9000, debug=True)
