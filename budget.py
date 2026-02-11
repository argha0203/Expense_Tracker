from database import get_session, engine
from models import Budget
from sqlalchemy import text

def set_budget():
    session = get_session()
    month = input("Month (YYYY-MM): ")
    limit = float(input("Budget Limit: "))

    budget = Budget(month=month, limit=limit)
    session.add(budget)
    session.commit()
    print("Budget set")

def check_budget():
    month = input("Month (YYYY-MM): ")

    query = text("""
        SELECT SUM(amount)
        FROM expenses
        WHERE date LIKE :month
    """)

    with engine.connect() as conn:
        spent = conn.execute(query, {"month": f"{month}%"}).scalar() or 0

    session = get_session()
    budget = session.query(Budget).filter_by(month=month).first()

    if not budget:
        print("No budget set for this month")
        return

    print(f"Spent: ₹{spent}")
    print(f"Budget: ₹{budget.limit}")

    if spent > budget.limit:
        print("Budget Exceeded!")
    else:
        print("Within Budget")
