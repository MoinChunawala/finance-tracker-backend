from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import date

import database
import schemas
import models
from dependencies import get_user_id, verify_admin
from services import transaction as transaction_service

router = APIRouter(prefix="/transactions", tags=["Transactions"])

@router.post("/", response_model=schemas.TransactionResponse, status_code=status.HTTP_201_CREATED)
def create_transaction(
    transaction: schemas.TransactionCreate,
    db: Session = Depends(database.get_db),
    user_id: str = Depends(get_user_id),
    _: str = Depends(verify_admin)  # Only admin can create
):
    return transaction_service.create_transaction(db=db, transaction=transaction, user_id=user_id)

@router.get("/", response_model=List[schemas.TransactionResponse])
def read_transactions(
    type: Optional[models.TransactionType] = Query(None, description="Filter by transaction type"),
    category: Optional[str] = Query(None, description="Filter by category"),
    start_date: Optional[date] = Query(None, description="Filter from this date"),
    end_date: Optional[date] = Query(None, description="Filter to this date"),
    skip: int = Query(0, ge=0),
    limit: int = Query(100, le=1000),
    db: Session = Depends(database.get_db),
    user_id: str = Depends(get_user_id)
):
    # Anyone authenticated (Viewer, Analyst, Admin) can read
    
    if start_date and end_date and start_date > end_date:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail="Hmm, start_date cannot be after end_date. Please check your filters."
        )

    # Just a small debug print to keep an eye on traffic locally
    print(f"[DEBUG] Fetching txns for user: {user_id} | skip: {skip}, limit: {limit}")

    results = transaction_service.get_transactions(
        db=db, user_id=user_id, type=type, category=category,
        start_date=start_date, end_date=end_date, skip=skip, limit=limit
    )
    
    if not results:
        # Not throwing a 404 here since empty lists are technically a valid response,
        # just felt like a good place to leave a note if we wanted to handle nothing found later
        pass

    return results

@router.get("/{transaction_id}", response_model=schemas.TransactionResponse)
def read_transaction(
    transaction_id: int,
    db: Session = Depends(database.get_db),
    user_id: str = Depends(get_user_id)
):
    db_transaction = transaction_service.get_transaction(db, transaction_id=transaction_id, user_id=user_id)
    if db_transaction is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Transaction not found")
    return db_transaction

@router.patch("/{transaction_id}", response_model=schemas.TransactionResponse)
def update_transaction(
    transaction_id: int,
    transaction_update: schemas.TransactionUpdate,
    db: Session = Depends(database.get_db),
    user_id: str = Depends(get_user_id),
    _: str = Depends(verify_admin)
):
    db_transaction = transaction_service.update_transaction(
        db=db, transaction_id=transaction_id, user_id=user_id, transaction_update=transaction_update
    )
    if db_transaction is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Transaction not found")
    return db_transaction

@router.delete("/{transaction_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_transaction(
    transaction_id: int,
    db: Session = Depends(database.get_db),
    user_id: str = Depends(get_user_id),
    _: str = Depends(verify_admin)
):
    success = transaction_service.delete_transaction(db=db, transaction_id=transaction_id, user_id=user_id)
    if not success:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Transaction not found")
