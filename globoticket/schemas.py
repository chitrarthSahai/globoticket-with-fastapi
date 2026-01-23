import datetime
import decimal

from pydantic import BaseModel


class Event(BaseModel):
    id: int
    product_code: str
    date: datetime.date
    price: decimal.Decimal
    name: str
    artist: str
    published: bool
    image: str
    content: str

