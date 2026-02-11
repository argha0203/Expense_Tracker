from database import engine
from sqlalchemy import text

def category_report():
    query = text("""
        SELECT c.name, SUM(e.amount) AS total
        FROM categories c
        JOIN expenses e ON c.id = e.category_id
        GROUP BY c.name
    """)

    with engine.connect() as conn:
        result = conn.execute(query)
        print("\n Category Wise Report")
        for row in result:
            print(f"{row[0]} : ₹{row[1]}")
