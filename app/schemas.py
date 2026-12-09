from pydantic import BaseModel, ConfigDict, HttpUrl


# Схемы категорий
class CategoryBase(BaseModel):
    title: str


class CategoryCreate(CategoryBase):
    pass


class CategoryUpdate(CategoryBase):
    pass


class CategoryResponse(CategoryBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

# Схемы книг
class BookBase(BaseModel):
    title: str
    description: str
    price: float
    url: HttpUrl
    category_id: int


class BookCreate(BookBase):
    pass


class BookUpdate(BookBase):
    pass


class BookResponse(BookBase):
    id: int
    description: str | None = None
    price: float | None = None
    url: HttpUrl | None = None

    model_config = ConfigDict(from_attributes=True)
