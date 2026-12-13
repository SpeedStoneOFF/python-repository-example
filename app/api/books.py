from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.db import get_db
from app.db import crud
from app.schemas import BookCreate, BookUpdate, BookResponse


router = APIRouter(
    prefix="/books",
    tags=["Books"]
)


# Получение всех книг с возможностью фильтрации по категории
@router.get("/", response_model=list[BookResponse])
def read_books(category_id: int | None = None, db: Session = Depends(get_db)):
    return crud.get_books(db, category_id=category_id)


# Получение книги по ID
@router.get("/{book_id}", response_model=BookResponse)
def read_book(book_id: int, db: Session = Depends(get_db)):
    book = crud.get_book(db, book_id)

    if book is None:
        raise HTTPException(
            status_code=404,
            detail="Книга не найдена"
        )

    return book


# Создание книги
@router.post("/", response_model=BookResponse, status_code=status.HTTP_201_CREATED)
def create_book(book: BookCreate, db: Session = Depends(get_db)):
    if book.category_id is not None:
        category = crud.get_category(db, book.category_id)

        if category is None:
            raise HTTPException(
                status_code=404,
                detail="Категория не найдена"
            )

    return crud.create_book(
        db=db,
        title=book.title,
        category_id=book.category_id,
        description=book.description,
        price=book.price,
        url=str(book.url)
    )


@router.put("/{book_id}", response_model=BookResponse)
def update_book(book_id: int, book: BookUpdate, db: Session = Depends(get_db)):
    existing_book = crud.get_book(db, book_id)

    if existing_book is None:
        raise HTTPException(
            status_code=404,
            detail="Книга не найдена"
        )

    if book.category_id is not None:
        category = crud.get_category(db, book.category_id)

        if category is None:
            raise HTTPException(
                status_code=404,
                detail="Категория не найдена"
            )

    return crud.update_book(
        db=db,
        book_id=book_id,
        title=book.title,
        description=book.description,
        price=book.price,
        url=str(book.url),
        category_id=book.category_id
    )

# Удаление книги
@router.delete("/{book_id}")
def delete_book(book_id: int, db: Session = Depends(get_db)):
    book = crud.delete_book(db, book_id)

    if book is None:
        raise HTTPException(
            status_code=404,
            detail="Книга не найдена"
        )

    return {"message": "Книга успешно удалена"}
