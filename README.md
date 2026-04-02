# Personal Finance Tracking API

This is a clean, well-structured backend for a personal finance application. It allows users to track their daily transactions (Income & Expenses) and get instant insights into their spending habits through categorical and monthly analytics.

The system is built with a focus on clean modular code, proper separation of concerns (keeping route logic separate from business rules), and a simple but effective role-based access system.

---

## Technical Design & Highlights

*   **FastAPI Framework:** Chosen for its performance, native Pydantic support for validation, and automatic Swagger docs.
*   **Layered Architecture:** 
    *   `routers/`: HTTP entry points.
    *   `services/`: Core logic and database interactions.
    *   `models.py`: Database schema definitions using SQLAlchemy.
    *   `schemas.py`: Data integrity and serialization using Pydantic.
*   **Validation:** Strict input handling ensures amounts are always positive, dates are valid, and required fields aren't skipped.
*   **Role-Based Security:** Mock headers (`X-Role`) allow us to differentiate between read-only Viewers, data-driven Analysts, and CRUD-enabled Admins without the overhead of a full OAuth system for this demonstration.

## Setup & Running Locally

1.  **Environment:** Ensure Python 3.9+ is installed.
2.  **Navigate & Install:**
    ```bash
    pip install -r requirements.txt
    ```
3.  **Run Server:**
    ```bash
    uvicorn main:app --reload
    ```
4.  **Explore Documention:** Go to [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) to try the API interactive interface.

## API Endpoints

### 💰 Transactions
*   `GET /transactions`: Filter by date range, type, or category. Supports pagination.
*   `POST /transactions`: Add new records (Admins only).
*   `GET /transactions/{id}`: View specific item details.
*   `PATCH /transactions/{id}`: Update records (Admins only).
*   `DELETE /transactions/{id}`: Remove a record (Admins only).

### 📊 Analytics
*(Requires Analyst or Admin role)*
*   `GET /analytics/summary`: Overall balance, total income/expense.
*   `GET /analytics/breakdown/{type}`: Sum of amounts per category.
*   `GET /analytics/monthly`: Historical trend of income vs expenses.

## Challenges & Future Improvements

While building this, I faced a few interesting design choices:

1.  **Handling Edge Cases in Aggregates:** In the analytics service, I noticed that querying empty tables could sometimes return `None` instead of `0`. I created a simple utility in `utils.py` to handle these scenarios gracefully and ensure the API doesn't crash on a fresh database.
2.  **Date Filtering:** Validating date ranges (ensuring end isn't before start) was added logically at the router level.
3.  **What's Next?**
    *   **Real Auth:** Transition from header-based roles to JWT tokens.
    *   **Precision:** If this grew into a real fintech app, I'd move from `Float` to `Decimal` (or storing everything in cents) to prevent rounding errors.
    *   **Alembic:** Move away from `create_all()` snapshots and use proper migrations once the database starts evolving.

---

**Submission Notes:** This project was developed step by step, focusing first on a reliable database model and then layering services and routes on top. It includes a `test_app.py` script that I used to manually verify all CRUD and analytics functionality before finalizing the API.
