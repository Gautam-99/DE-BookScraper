from ingestion.scraper import books_data
from validation.validate import validate_books
from schema.monitor import check_schema
from storage.db import engine, SessionLocal
from storage.models import Base, Book


def run():
    data = books_data()
    data = validate_books(data)
    check_schema(data)
    

    Base.metadata.create_all(engine)

    db = SessionLocal()

    try:
        for item in data:
            book = Book(
                title=item["title"],
                price=item["price"]
            )
            db.add(book)

        db.commit()

    except Exception as e:
        db.rollback()
        raise e

    finally:
        db.close()


if __name__ == "__main__":
    run()