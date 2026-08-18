account_risk = {
    "user_alpha": "low",
    "user_beta": "medium",
    "user_gamma": "High"
}
def analyze_transaction(user, amount):
    risk = account_risk.get(user, "Low")

    if risk == "High" and amount > 50000:
        return {"status": "BLOCKED","risk":risk,"message": f"Suspicious amount ₹{amount} for high-risk user."}
    elif risk == "Medium" and amount > 10000:
        return {"status":"Review","risk":risk,"message":f"amount ₹{amount} exceeds medium-risk threshold."}
    else:
        return {"status":"Approved", "risk":risk, "message":"Transaction verified successfully."}
    
print(analyze_transaction("user_beta", 60000))
print(analyze_transaction("user_alpha", 25000))