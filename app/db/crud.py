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


# Создание книги
def create_book(db: Session, title: str, author: str, category_id: int):
    book = Book(
        title=title,
        author=author,
        category_id=category_id
    )
    db.add(book)
    db.commit()
    db.refresh(book)
    return book


# Получение всех книг
def get_books(db: Session):
    return db.query(Book).all()


# Обновление книги
def update_book(db: Session, book_id: int, title: str, author: str):
    book = db.query(Book).filter(Book.id == book_id).first()

    if book:
        book.title = title
        book.author = author
        db.commit()
        db.refresh(book)

    return book


# Удаление книги
def delete_book(db: Session, book_id: int):
    book = db.query(Book).filter(Book.id == book_id).first()

    if book:
        db.delete(book)
        db.commit()

    return book