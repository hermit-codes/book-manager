books = [
    {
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
print(f"{books[0]['title']} by {books[0]['author']}")
print(f"{books[1]['title']} by {books[1]['author']}")
print(f"{books[2]['title']} by {books[2]['author']}")
print(f"Total Books: {len(books)}")
