print("Hello, World!")

from app.db.db import SessionLocal
from app.db.crud import get_books, get_categories

from fastapi import FastAPI
from app.api import books, categories
from app.db.db import Base, engine

def main():
    db = SessionLocal()

    try:
        print("=== Категории ===")
        for category in get_categories(db):
            print(f"{category.id}. {category.name}")

        print("\n=== Книги ===")
        for book in get_books(db):
            category_name = book.category.name if book.category else "Без категории"
            
            print(
                f"{book.id}. {book.title} — {book.author} "
                f"(категория: {category_name})"
                )

    finally:
        db.close()


if __name__ == "__main__":
    main()

# Создание таблиц при запуске
Base.metadata.create_all(bind=engine)

# Создание FastAPI-приложения
app = FastAPI(
    title="Book Library API",
    description="API для управления библиотекой книг и категориями",
    version="1.0.0"
)

# Подключение маршрутов
app.include_router(books.router)
app.include_router(categories.router)


# Проверка работоспособности API
@app.get("/health", tags=["Health"])
def health_check():
    return {"status": "ok"}
