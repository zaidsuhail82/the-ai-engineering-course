"""What a good invoice looks like, and the sums it has to pass."""
from pydantic import BaseModel, field_validator, model_validator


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

    @field_validator("invoice_date")
    def year_makes_sense(cls, value, info):
        this_year = info.context["today"].year
        allowed = str(this_year), str(this_year - 1)
        if value and not any(year in value for year in allowed):
            raise ValueError(f"check the year, it says {value}")
        return value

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
