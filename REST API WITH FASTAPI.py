from fastapi import FastAPI # type: ignore
from pydantic import BaseModel

app = FastAPI(title="UPI-Guard Fraud Detection Engine")

account_risk = {
    "user_alpha": "Low",
    "user_beta": "High",
    "user_gamma": "Medium"
}

class TransactionRequest(BaseModel):
    user: str
    amount: float

@app.post("/analyze")
def analyze_transaction(txn: TransactionRequest):
    risk = account_risk.get(txn.user,"low")

    if risk == "High" and txn.amount > 50000:
        return {"status": "Blocked","risk":risk,"message":f"Suspicious amount ₹{txn.amount} for high-risk user."}
    elif risk == "Medium" and txn.amount > 10000:
        return {"status":"Review", "risk": risk,"message":f"Amount ₹{txn.amount} exceeds medium-risk threshold."}
    else:
        return {"status": "Approved", "risk": risk,"message": "Transaction verified successfully."}