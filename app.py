from flask import Flask, abort, render_template, request
from books import books, get_book_by_id, get_reading_progress, group_books_by_status

app = Flask(__name__)
app.add_template_filter(get_reading_progress, "reading_progress")


@app.route("/")
def home():
    return render_template("index.html", books=books)


@app.route("/library")
def library():
    return render_template(
        "index.html",
        books=books,
        shelves=group_books_by_status(books),
    )


@app.route("/books/add", methods=["GET", "POST"])
def add_book():
    if request.method == "POST":
        return "Book form submitted successfully!"

    return render_template("add_book.html")


@app.route("/books/<int:book_id>")
def book_details(book_id):
    book = get_book_by_id(books, book_id)

    if book is None:
        abort(404)

    return render_template("book_details.html", book=book)
