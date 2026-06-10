from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.schemas.expense import ExpenseCreate, ExpenseResponse, CategorySummary

router = APIRouter(prefix="/expenses", tags=["Expenses"])


@router.post("/", response_model=ExpenseResponse)
def create_expense(expense: ExpenseCreate, db: Session = Depends(get_db)):
    # TODO: implement — save expense, evaluate alert rules
    pass


@router.get("/", response_model=List[ExpenseResponse])
def list_expenses(db: Session = Depends(get_db)):
    # TODO: implement — support filters (category, date range)
    pass


@router.get("/summary", response_model=List[CategorySummary])
def get_summary(db: Session = Depends(get_db)):
    # TODO: implement — return totals grouped by category
    pass
