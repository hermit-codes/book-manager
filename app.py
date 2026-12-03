from flask import Flask, render_template
from books import books

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html", books=books)


@app.route("/library")
def library():
    return render_template("index.html", books=books)


@app.route("/books/add")
def add_book():
    return render_template("add_book.html")
