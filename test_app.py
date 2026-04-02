from fastapi.testclient import TestClient
from main import app
from database import Base, engine
import pytest

# Reset database
Base.metadata.drop_all(bind=engine)
Base.metadata.create_all(bind=engine)

client = TestClient(app)

def run_tests():
    print("Testing CRUD and App...")
    
    # 1. Test POST Create Transaction (Admin)
    res = client.post(
        "/transactions/",
        headers={"X-User-Id": "user123", "X-Role": "Admin"},
        json={
            "amount": 100.50,
            "type": "income",
            "category": "Salary",
            "date": "2023-11-01",
            "notes": "November Salary"
        }
    )
    print("Create Income:", res.status_code, res.json())
    
    res2 = client.post(
        "/transactions/",
        headers={"X-User-Id": "user123", "X-Role": "Admin"},
        json={
            "amount": 50.00,
            "type": "expense",
            "category": "Groceries",
            "date": "2023-11-05", # corrected date to valid YYYY-MM-DD
        }
    )
    print("Create Expense:", res2.status_code, res2.json())

    # 2. Test GET Transactions without filters
    res_get = client.get("/transactions/", headers={"X-User-Id": "user123", "X-Role": "Viewer"})
    print("Get All User Txns:", res_get.status_code, "Count:", len(res_get.json()))

    # 3. Test Filters
    res_filter = client.get("/transactions/?type=income", headers={"X-User-Id": "user123", "X-Role": "Viewer"})
    print("Filter Income:", res_filter.status_code, "Count:", len(res_filter.json()))

    # 4. Test Summary Analytics
    res_summary = client.get("/analytics/summary", headers={"X-User-Id": "user123", "X-Role": "Analyst"})
    print("Analytics Summary:", res_summary.status_code, res_summary.json())

    # 5. Test Breakdown
    res_breakdown = client.get("/analytics/breakdown/income", headers={"X-User-Id": "user123", "X-Role": "Analyst"})
    print("Analytics Breakdown:", res_breakdown.status_code, res_breakdown.json())

if __name__ == "__main__":
    run_tests()
