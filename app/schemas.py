from decimal import Decimal

from pydantic import BaseModel, ConfigDict, HttpUrl, Field, field_validator

# Схемы категорий
class CategoryBase(BaseModel):
    title: str = Field(min_length=1, max_length=100)

    @field_validator("title")
    @classmethod
    def validate_title(cls, value):
        if not value.strip():
            raise ValueError("Название категории не может состоять только из пробелов")
        return value.strip()


class CategoryCreate(CategoryBase):
    pass


class CategoryUpdate(CategoryBase):
    pass


class CategoryResponse(CategoryBase):
    id: int
    model_config = ConfigDict(from_attributes=True)


# Схемы книг
class BookBase(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    description: str = Field(max_length=2000)
    price: Decimal = Field(ge=0, max_digits=10, decimal_places=2)
    url: HttpUrl
    category_id: int | None = Field(default=None, gt=0)

    @field_validator("title")
    @classmethod
    def validate_title(cls, value):
        if not value.strip():
            raise ValueError("Название книги не может состоять только из пробелов")
        return value.strip()


class BookCreate(BookBase):
    pass


class BookUpdate(BookBase):
    pass


class BookResponse(BookBase):
    id: int
    description: str | None = None
    price: Decimal | None = None
    url: HttpUrl | None = None

    model_config = ConfigDict(from_attributes=True)
