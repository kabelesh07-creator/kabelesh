from flask import Flask, render_template, request, redirect, url_for, flash
from pymongo import MongoClient
from bson import ObjectId

app = Flask(__name__)
app.secret_key = "supersecretkey"

# MongoDB connection
client = MongoClient("mongodb+srv://kabelesh:kabe_2008@cluster0.pd3zrss.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0")
db = client["expense_tracker"]
expenses_collection = db["expenses"]

@app.route("/")
def index():
    expenses = list(expenses_collection.find())
    return render_template("index.html", expenses=expenses)

@app.route("/add", methods=["POST"])
def add_expense():
    name = request.form.get("name")
    amount = request.form.get("amount")
    friends = request.form.get("friends")

    if not name or not amount or not friends:
        flash("All fields are required!", "error")
        return redirect(url_for("index"))

    try:
        amount = float(amount)
        friends_count = int(friends)
        split_amount = round(amount / friends_count, 2)
    except ValueError:
        flash("Invalid number format!", "error")
        return redirect(url_for("index"))

    expense_data = {
        "name": name,
        "amount": amount,
        "friends": friends_count,
        "split_amount": split_amount
    }

    expenses_collection.insert_one(expense_data)
    flash("Expense added successfully!", "success")
    return redirect(url_for("index"))

@app.route("/delete/<expense_id>")
def delete_expense(expense_id):
    expenses_collection.delete_one({"_id": ObjectId(expense_id)})
    flash("Expense deleted!", "success")
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
