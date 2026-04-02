from fastapi import FastAPI
from database import engine
import models
from routers import transactions, analytics

from utils import get_current_timestamp

# Create the database tables on startup. 
# TODO: we might want to use Alembic for migrations later instead of create_all()
models.Base.metadata.create_all(bind=engine)
print(f"[{get_current_timestamp()}] DB tables initialized.")

app = FastAPI(
    title="Personal Finance API",
    description="A simple API to track income, expenses, and view financial analytics.",
    version="1.0.0"
)

app.include_router(transactions.router)
app.include_router(analytics.router)

@app.get("/", tags=["Health Summary"])
def root():
    return {"message": "Welcome to the Personal Finance Tracking API. Visit /docs for the Swagger Documentation."}
