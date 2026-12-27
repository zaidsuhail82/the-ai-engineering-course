"""What a good order looks like, and the rules it has to pass."""
import re
from typing import Literal

from pydantic import BaseModel, field_validator


class Order(BaseModel):
    customer: str | None
    order_number: str | None
    item: str | None
    quantity: int | None
    unit_price: float | None
    wants: Literal["refund", "replacement", "cancel", "find_order"] | None

    @field_validator("customer")
    def tidy_name(cls, value):
        if value and value.islower():
            return value.title()
        return value

    @field_validator("quantity", "unit_price")
    def more_than_zero(cls, value):
        if value is not None and value <= 0:
            raise ValueError("must be more than zero, or null")
        return value

    @field_validator("order_number")
    def looks_like_ours(cls, value):
        if value and not re.fullmatch(r"[A-Z]-\d{5}", value):
            raise ValueError("an order number is one capital letter, a dash and five digits")
        return value

    @field_validator("order_number")
    def is_in_the_email(cls, value, info):
        if value and value[2:] not in info.context["email"]:
            raise ValueError("this order number is not in the email")
        return value
