books = [
    {
        "id": 1,
        "title": "Dune",
        "author": "Frank Herbert",
        "genre": "Science Fiction",
        "status": "Currently Reading",
        "total_pages": 412,
        "pages_read": 150,
        "rating": 4.5,
        "is_finished": False,
        "personal_blurb": None,
    },
    {
        "id": 2,
        "title": "Dracula",
        "author": "Bram Stoker",
        "genre": "Horror",
        "status": "Not Started",
        "total_pages": 418,
        "pages_read": 0,
        "rating": None,
        "is_finished": False,
        "personal_blurb": None,
    },
    {
        "id": 3,
        "title": "1984",
        "author": "George Orwell",
        "genre": "Dystopian Fiction",
        "status": "Finished",
        "total_pages": 328,
        "pages_read": 328,
        "rating": 5.0,
        "is_finished": True,
        "personal_blurb": "A powerful exploration of surveillance and control",
    },
]


# Displays ONE book
def display_book(book):
    print(f"{book['title']} by {book['author']}")


# Iterates thru our books
def display_collection(collection):
    for book in collection:
        display_book(book)


# Returns the collection size
def get_total_books(collection):
    return len(collection)


def get_book_by_id(collection, book_id):
    for book in collection:
        if book["id"] == book_id:
            return book
    return None


if __name__ == "__main__":
    display_collection(books)
    print(f"Total Books: {get_total_books(books)}")

    selected_book = get_book_by_id(books, 2)

    if selected_book is not None:
        print(f"Found Book: {selected_book['title']}")
    else:
        print("Book not found")
