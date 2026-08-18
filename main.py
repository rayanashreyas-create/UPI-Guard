from fastapi import FastAPI,Depends # type: ignore
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import declarative_base, sessionmaker, Session
from fastapi import FastAPI, Depends, HTTPException
from fastapi.security.api_key import APIKeyHeader


API_KEY = "super-secret-api-key"
api_key_header = APIKeyHeader(name="X-API-KEY", auto_error=False)

def verify_api_key(api_key: str = Depends(api_key_header)):
    if api_key != API_KEY:
        raise HTTPException(status_code=403, detail="Invalid or missing API key")
    return api_key

DATABASE_URL= "sqlite:///./transactions.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


class Transaction(Base):
    __tablename__ = "transactions"
    id = Column(Integer, primary_key=True, index=True)
    user = Column(String, index=True)
    amount = Column(Float)
    risk = Column(String)
    status = Column(String)
    message = Column(String)

Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

app = FastAPI(title="UPI-Guard Fraud Detection Engine")

account_risk = {
    "user_alpha": "Low",
    "user_beta": "High",
    "user_gamma": "Medium"
}

class TransactionRequest(BaseModel):
    user: str
    amount: float

@app.post("/analyze", dependencies=[Depends(verify_api_key)])
def analyze_transaction(txn: TransactionRequest, db: Session = Depends(get_db)):
    risk = account_risk.get(txn.user,"Low")

    if risk == "High" and txn.amount > 50000:
        status = "Blocked"
        message = f"Suspicious amount ₹{txn.amount} for high-risk user."
    elif risk == "Medium" and txn.amount > 10000:
        status = "Review"
        message = f"Amount ₹{txn.amount} flagged for review."
    else:
        status = "Approved"
        message = "Transaction verified successfully."

    db_txn = Transaction(
        user=txn.user, amount=txn.amount, risk=risk, status=status, message=message # type: ignore
    )
    db.add(db_txn) # type: ignore
    db.commit() # type: ignore
    db.refresh(db_txn) # type: ignore

    return {"id": db_txn.id, "status": status, "risk": risk, "message": message}

@app.get("/transactions")
def get_transactions(db: Session = Depends(get_db)):
    return db.query(Transaction).all()