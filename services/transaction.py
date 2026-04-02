from sqlalchemy.orm import Session
from datetime import date
from typing import Optional, List
import models
import schemas

def get_transaction(db: Session, transaction_id: int, user_id: str):
    # fetches a single txn by id and checks user
    return db.query(models.Transaction).filter(
        models.Transaction.id == transaction_id,
        models.Transaction.user_id == user_id
    ).first()

def get_transactions(
    db: Session, 
    user_id: str, 
    type: Optional[models.TransactionType] = None,
    category: Optional[str] = None,
    start_date: Optional[date] = None,
    end_date: Optional[date] = None,
    skip: int = 0,
    limit: int = 100
):
    query = db.query(models.Transaction).filter(models.Transaction.user_id == user_id)
    
    if type:
        query = query.filter(models.Transaction.type == type)
    if category:
        query = query.filter(models.Transaction.category == category)
    if start_date:
        query = query.filter(models.Transaction.date >= start_date)
    if end_date:
        query = query.filter(models.Transaction.date <= end_date)
        
    return query.offset(skip).limit(limit).all()

def create_transaction(db: Session, transaction: schemas.TransactionCreate, user_id: str):
    txn = models.Transaction(
        **transaction.model_dump(), 
        user_id=user_id
    )
    db.add(txn)
    db.commit()
    db.refresh(txn) # to get the generated id
    return txn

def update_transaction(db: Session, transaction_id: int, user_id: str, transaction_update: schemas.TransactionUpdate):
    db_transaction = get_transaction(db, transaction_id, user_id)
    if not db_transaction:
        return None
    
    update_data = transaction_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_transaction, key, value)
        
    db.commit()
    db.refresh(db_transaction)
    return db_transaction

def delete_transaction(db: Session, transaction_id: int, user_id: str):
    db_transaction = get_transaction(db, transaction_id, user_id)
    if not db_transaction:
        return False
        
    db.delete(db_transaction)
    db.commit()
    return True
