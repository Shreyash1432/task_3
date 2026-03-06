from flask import Flask, request, redirect
from pymongo import MongoClient

app = Flask(__name__)

client = pymongo.MongoClient("mongodb+srv://dummy:1234@cluster0.gcoc7xp.mongodb.net/?appName=Cluster0")
db = client["todo_db"]
collection = db["todo_items"]

@app.route('/submittodoitem', methods=['POST'])
def submit_todo():

    itemName = request.form.get("itemName")
    itemDescription = request.form.get("itemDescription")

    data = {
        "itemName": itemName,
        "itemDescription": itemDescription
    }

    collection.insert_one(data)

    return "Item Stored Successfully"

if __name__ == "__main__":
    app.run(debug=True)