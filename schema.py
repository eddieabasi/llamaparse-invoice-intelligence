from pydantic import BaseModel, Field
from typing import Optional
from datetime import date


class LineItem(BaseModel):
    description: str
    quantity: Optional[float] = None
    unit_price: Optional[float] = None
    total: float


class Invoice(BaseModel):
    vendor_name: str
    invoice_number: Optional[str] = None
    invoice_date: Optional[str] = None
    due_date: Optional[str] = None
    currency: str = "USD"
    subtotal: Optional[float] = None
    tax: Optional[float] = None
    total: float
    line_items: list[LineItem] = Field(default_factory=list)
    confidence: float = Field(ge=0.0, le=1.0, description="Extraction confidence 0-1")
