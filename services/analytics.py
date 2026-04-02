from sqlalchemy.orm import Session
from sqlalchemy import func
import models
import schemas
from typing import List
from utils import calc_net_balance

def get_summary(db: Session, user_id: str) -> schemas.SummaryResponse:
    # get totals for the user
    # sometimes I noticed queries returning None if no records, so using scalar() or 0.0
    income = db.query(func.sum(models.Transaction.amount)).filter(
        models.Transaction.user_id == user_id,
        models.Transaction.type == models.TransactionType.INCOME
    ).scalar() or 0.0

    expense = db.query(func.sum(models.Transaction.amount)).filter(
        models.Transaction.user_id == user_id,
        models.Transaction.type == models.TransactionType.EXPENSE
    ).scalar() or 0.0

    return schemas.SummaryResponse(
        total_income=income,
        total_expenses=expense,
        current_balance=calc_net_balance(income, expense)
    )

def get_category_breakdown(db: Session, user_id: str, type: models.TransactionType) -> List[schemas.CategoryBreakdown]:
    results = db.query(models.Transaction.category, func.sum(models.Transaction.amount)).filter(
        models.Transaction.user_id == user_id,
        models.Transaction.type == type
    ).group_by(models.Transaction.category).all()

    return [schemas.CategoryBreakdown(category=row[0], total_amount=row[1]) for row in results]

def get_monthly_summary(db: Session, user_id: str) -> List[schemas.MonthlySummary]:
    # Grouping by month. In SQLite strftime works, might need changing if we move to PostgreSQL later.
    month_expr = func.strftime('%Y-%m', models.Transaction.date)
    
    query_result = db.query(
        month_expr.label("month"),
        models.Transaction.type,
        func.sum(models.Transaction.amount).label("total")
    ).filter(
        models.Transaction.user_id == user_id
    ).group_by(
        month_expr,
        models.Transaction.type
    ).all()

    summary_dict = {}
    for row in query_result:
        month = row.month
        t_type = row.type
        amount = row.total

        if month not in summary_dict:
            summary_dict[month] = {"total_income": 0.0, "total_expenses": 0.0}
            
        if t_type == models.TransactionType.INCOME:
            summary_dict[month]["total_income"] += amount
        elif t_type == models.TransactionType.EXPENSE:
            summary_dict[month]["total_expenses"] += amount

    results = []
    for month in sorted(summary_dict.keys()):
        inc = summary_dict[month]["total_income"]
        exp = summary_dict[month]["total_expenses"]
        results.append(schemas.MonthlySummary(
            month=month,
            total_income=inc,
            total_expenses=exp,
            balance=calc_net_balance(inc, exp)
        ))
        
    return results
