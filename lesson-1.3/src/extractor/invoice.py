"""What a good invoice looks like, and the sums it has to pass."""
from pydantic import BaseModel, model_validator


def same(a, b):
    return abs(a - b) < 0.005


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

    @model_validator(mode="after")
    def sums_are_right(self):
        if None in (self.subtotal, self.vat, self.total):
            raise ValueError("there is an amount missing")
        for line in self.lines:
            if not same(line.quantity * line.unit_price, line.amount):
                raise ValueError(f"{line.item}: the amount is wrong")
        if not same(sum(line.amount for line in self.lines), self.subtotal):
            raise ValueError("the lines do not add up to the subtotal")
        if not same(self.subtotal + self.vat, self.total):
            raise ValueError("subtotal plus VAT is not the total")
        return self


class Total(BaseModel):
    total: float | None
