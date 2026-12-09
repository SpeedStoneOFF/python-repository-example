from sqlalchemy.orm import Session
from app.db.models import Book, Category


# Создание категории
def create_category(db: Session, name: str):
    category = Category(name=name)
    db.add(category)
    db.commit()
    db.refresh(category)
    return category


# Получение всех категорий
def get_categories(db: Session):
    return db.query(Category).all()


# Получение категории по ID
def get_category(db: Session, category_id: int):
    return db.query(Category).filter(Category.id == category_id).first()


# Обновление категории
def update_category(db: Session, category_id: int, title: str):
    category = get_category(db, category_id)

    if category:
        category.name = title
        db.commit()
        db.refresh(category)

    return category


# Удаление категории
def delete_category(db: Session, category_id: int):
    category = get_category(db, category_id)

    if category:
        db.delete(category)
        db.commit()

    return category


# Создание книги
def create_book(
    db: Session,
    title: str,
    author: str = "Не указан",
    category_id: int | None = None,
    description: str | None = None,
    price: float | None = None,
    url: str | None = None
):
    book = Book(
        title=title,
        author=author,
        category_id=category_id,
        description=description,
        price=price,
        url=str(url) if url else None
    )

    db.add(book)
    db.commit()
    db.refresh(book)
    return book


# Получение всех книг
def get_books(db: Session, category_id: int | None = None):
    query = db.query(Book)

    if category_id is not None:
        query = query.filter(Book.category_id == category_id)

    return query.all()


# Получение книги по ID
def get_book(db: Session, book_id: int):
    return db.query(Book).filter(Book.id == book_id).first()


# Обновление книги
def update_book(
    db: Session,
    book_id: int,
    title: str | None = None,
    author: str | None = None,
    description: str | None = None,
    price: float | None = None,
    url: str | None = None,
    category_id: int | None = None
):
    book = get_book(db, book_id)

    if book:
        if title is not None:
            book.title = title
        if author is not None:
            book.author = author
        if description is not None:
            book.description = description
        if price is not None:
            book.price = price
        if url is not None:
            book.url = str(url)
        if category_id is not None:
            book.category_id = category_id

        db.commit()
        db.refresh(book)

    return book


# Удаление книги
def delete_book(db: Session, book_id: int):
    book = get_book(db, book_id)

    if book:
        db.delete(book)
        db.commit()

    return book

