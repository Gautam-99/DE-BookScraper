from storage.db import SessionLocal
from storage.models import Book


def get_books():
    db = SessionLocal()

    try:
        books = db.query(Book).all()

        return [
            {
                "id": b.id,
                "title": b.title,
                "price": b.price
            }
            for b in books
        ]

    finally:
        db.close()
        
def get_books_under_price(price):
    db = SessionLocal()

    try:
        price = float(price)
        print(type(price), price)
        books = db.query(Book).filter(Book.price < price).all()

        return [
            {
                "id": b.id,
                "title": b.title,
                "price": b.price
            }
            for b in books
        ]

    finally:
        db.close()
        
def get_book_by_id(book_id):
    db = SessionLocal()

    try:
        return db.query(Book).filter(Book.id == book_id).first()

    finally:
        db.close()
def get_limited_books(limit):
    db = SessionLocal()

    try:
        books = db.query(Book).limit(limit).all()

        return [
            {
                "id": b.id,
                "title": b.title,
                "price": b.price
            }
            for b in books
        ]

    finally:
        db.close()

def search_books(keyword):
    db = SessionLocal()

    try:
        books = db.query(Book).filter(Book.title.contains(keyword)).all()

        return [
            {
                "id": b.id,
                "title": b.title,
                "price": b.price
            }
            for b in books
        ]

    finally:
        db.close()
        
if __name__ == "__main__":
    data = get_books()
    print(data)