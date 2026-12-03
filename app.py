from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/library")
def library():
    return render_template("index.html")


@app.route("/books/add")
def add_book():
    return "Add a new book"
