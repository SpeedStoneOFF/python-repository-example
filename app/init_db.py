from app.db.db import Base, SessionLocal, engine
from app.db.models import Book, Category

# Создание таблиц
Base.metadata.create_all(bind=engine)


def init_db():
    db = SessionLocal()

    try:
        # Создаём категории
        categories = [
            Category(name="Фантастика"),
            Category(name="Детектив"),
            Category(name="Роман"),
        ]

        db.add_all(categories)
        db.commit()

        # Получаем категории из базы
        categories = db.query(Category).all()

        # Создаём книги
        books = [
            Book(
                title="Дюна",
                author="Фрэнк Герберт",
                category_id=categories[0].id,
            ),
            Book(
                title="Убийство в Восточном экспрессе",
                author="Агата Кристи",
                category_id=categories[1].id,
            ),
            Book(
                title="Война и мир",
                author="Лев Толстой",
                category_id=categories[2].id,
            ),
        ]

        db.add_all(books)
        db.commit()

        print("База данных успешно заполнена!")

    finally:
        db.close()


if __name__ == "__main__":
    init_db()