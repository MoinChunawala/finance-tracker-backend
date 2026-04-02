from sqlalchemy import Column, Integer, String, Float, Date, Enum, Text
import enum
from database import Base

class TransactionType(str, enum.Enum):
    INCOME = "income"
    EXPENSE = "expense"

class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String, index=True, nullable=False)
    amount = Column(Float, nullable=False)
    type = Column(Enum(TransactionType), nullable=False)
    category = Column(String, index=True, nullable=False)
    date = Column(Date, index=True, nullable=False)
    notes = Column(Text, nullable=True)

    def __repr__(self):
        # helpful for printing while debugging
        return f"<Transaction {self.id} | {self.type} | {self.amount}>"
