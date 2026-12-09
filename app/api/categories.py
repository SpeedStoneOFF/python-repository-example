from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.db import get_db
from app.db import crud
from app.schemas import CategoryCreate, CategoryUpdate, CategoryResponse


router = APIRouter(
    prefix="/categories",
    tags=["Categories"]
)


# Получение всех категорий
@router.get("/", response_model=list[CategoryResponse])
def read_categories(db: Session = Depends(get_db)):
    return crud.get_categories(db)


# Получение категории по ID
@router.get("/{category_id}", response_model=CategoryResponse)
def read_category(category_id: int, db: Session = Depends(get_db)):
    category = crud.get_category(db, category_id)

    if category is None:
        raise HTTPException(status_code=404, detail="Категория не найдена")

    return category


# Создание категории
@router.post("/", response_model=CategoryResponse, status_code=status.HTTP_201_CREATED)
def create_category(category: CategoryCreate, db: Session = Depends(get_db)):
    return crud.create_category(db, name=category.title)


# Обновление категории
@router.put("/{category_id}", response_model=CategoryResponse)
def update_category(
    category_id: int,
    category: CategoryUpdate,
    db: Session = Depends(get_db)
):
    updated = crud.update_category(db, category_id, title=category.title)

    if updated is None:
        raise HTTPException(status_code=404, detail="Категория не найдена")

    return updated


# Удаление категории
@router.delete("/{category_id}")
def delete_category(category_id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_category(db, category_id)

    if deleted is None:
        raise HTTPException(status_code=404, detail="Категория не найдена")

    return {"message": "Категория успешно удалена"}
