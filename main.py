from ingestion.scraper import books_data
from validation.validate import validate_books
from schema.monitor import check_schema

if __name__ == "__main__":
    raw = books_data()
    clean = validate_books(raw)
    check_schema(clean)

    print(clean)