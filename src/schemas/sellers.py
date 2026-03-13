from pydantic import BaseModel, ConfigDict

from .books import ReturnedBook

__all__ = [
    "IncomingSeller",
    "ReturnedSeller",
    "ReturnedSellerWithBooks",
    "ReturnedAllSellers",
    "UpdateSeller",
]


class BaseSeller(BaseModel):
    first_name: str
    last_name: str
    e_mail: str


class IncomingSeller(BaseSeller):
    password: str


class UpdateSeller(BaseModel):
    first_name: str
    last_name: str
    e_mail: str


class ReturnedSeller(BaseSeller):
    id: int

    model_config = ConfigDict(from_attributes=True)


class ReturnedSellerWithBooks(BaseSeller):
    id: int
    books: list[ReturnedBook]

    model_config = ConfigDict(from_attributes=True)


class ReturnedAllSellers(BaseModel):
    sellers: list[ReturnedSeller]

    model_config = ConfigDict(from_attributes=True)