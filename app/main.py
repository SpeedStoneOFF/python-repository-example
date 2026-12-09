print("Hello, World!")

from app.db.db import SessionLocal
from app.db.crud import get_books, get_categories


def main():
    db = SessionLocal()

    try:
        print("=== Категории ===")
        for category in get_categories(db):
            print(f"{category.id}. {category.name}")

        print("\n=== Книги ===")
        for book in get_books(db):
            print(
                f"{book.id}. {book.title} — {book.author} "
                f"(категория: {book.category.name})"
            )

    finally:
        db.close()


if __name__ == "__main__":
    main()
