"""What a good invoice looks like."""
from pydantic import BaseModel


class Line(BaseModel):
    item: str
    quantity: int
    unit_price: float
    amount: float


class Invoice(BaseModel):
    supplier: str | None
    invoice_number: str | None
    invoice_date: str | None
    lines: list[Line]
    subtotal: float | None
    vat: float | None
    total: float | None
