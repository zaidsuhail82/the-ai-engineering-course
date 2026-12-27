"""What a good order looks like."""
from typing import Literal

from pydantic import BaseModel


class Order(BaseModel):
    customer: str | None
    order_number: str | None
    item: str | None
    quantity: int | None
    unit_price: float | None
    wants: Literal["refund", "replacement", "cancel", "find_order"] | None
