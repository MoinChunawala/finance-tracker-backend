from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

import database
import schemas
import models
from dependencies import get_user_id, verify_analyst_or_admin
from services import analytics as analytics_service

router = APIRouter(prefix="/analytics", tags=["Analytics"])

@router.get("/summary", response_model=schemas.SummaryResponse)
def get_summary(
    db: Session = Depends(database.get_db),
    user_id: str = Depends(get_user_id),
    _: str = Depends(verify_analyst_or_admin)
):
    return analytics_service.get_summary(db=db, user_id=user_id)

@router.get("/breakdown/{type}", response_model=List[schemas.CategoryBreakdown])
def get_category_breakdown(
    type: models.TransactionType,
    db: Session = Depends(database.get_db),
    user_id: str = Depends(get_user_id),
    _: str = Depends(verify_analyst_or_admin)
):
    return analytics_service.get_category_breakdown(db=db, user_id=user_id, type=type)

@router.get("/monthly", response_model=List[schemas.MonthlySummary])
def get_monthly_summary(
    db: Session = Depends(database.get_db),
    user_id: str = Depends(get_user_id),
    _: str = Depends(verify_analyst_or_admin)
):
    return analytics_service.get_monthly_summary(db=db, user_id=user_id)
