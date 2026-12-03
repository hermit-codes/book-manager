from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return "Welcome to Book Manager!"


@app.route("/library")
def library():
    return "My Library"


@app.route("/books/add")
def add_book():
    return "Add a new book"
