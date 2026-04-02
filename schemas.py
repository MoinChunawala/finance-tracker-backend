from pydantic import BaseModel, Field
from datetime import date
from typing import Optional
from models import TransactionType

class TransactionBase(BaseModel):
    amount: float = Field(..., gt=0, description="Amount must be greater than 0")
    type: TransactionType
    category: str = Field(..., min_length=1, description="Category is required")
    date: date
    notes: Optional[str] = None

class TransactionCreate(TransactionBase):
    # leaving this empty for now in case we need to add fields 
    # that are ONLY required during creation (like a captcha token maybe?)
    pass

class TransactionUpdate(BaseModel):
    amount: Optional[float] = Field(None, gt=0, description="Amount must be greater than 0")
    type: Optional[TransactionType] = None
    category: Optional[str] = Field(None, min_length=1)
    date: Optional[date] = None
    notes: Optional[str] = None

class TransactionResponse(TransactionBase):
    id: int
    user_id: str

    class Config:
        from_attributes = True

class SummaryResponse(BaseModel):
    total_income: float
    total_expenses: float
    current_balance: float

class CategoryBreakdown(BaseModel):
    category: str
    total_amount: float

class MonthlySummary(BaseModel):
    month: str # Format: YYYY-MM
    total_income: float
    total_expenses: float
    balance: float
