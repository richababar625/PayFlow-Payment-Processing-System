
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from uuid import uuid4
from datetime import datetime

# Initialize our application
app = FastAPI(
    title="PayFlow Payment API",
    description="Simulated digital payment processing system",
    version="1.0.0"
)

# Supported payment methods
SUPPORTED_METHODS = ["UPI", "IMPS", "NEFT", "CARD"]


# Define payment request structure
class PaymentRequest(BaseModel):
    customer_id: str
    amount: float = Field(gt=0)
    currency: str = "INR"
    payment_method: str
    idempotency_key: str


# Payment initiation endpoint
@app.post("/payments/initiate")
def initiate_payment(payment: PaymentRequest):

    # Validate payment method
    if payment.payment_method.upper() not in SUPPORTED_METHODS:
        raise HTTPException(
            status_code=400,
            detail="Unsupported payment method"
        )

    # Generate unique transaction ID
    transaction_id = "PAY-" + str(uuid4())[:8].upper()

    # Simulate payment processing
    payment_status = "SUCCESS"

    # Prepare API response
    return {
        "transaction_id": transaction_id,
        "customer_id": payment.customer_id,
        "amount": payment.amount,
        "currency": payment.currency,
        "payment_method": payment.payment_method.upper(),
        "status": payment_status,
        "created_at": datetime.now().isoformat(),
        "message": "Payment processed successfully"
    }


# Health check endpoint
@app.get("/")
def health_check():
    return {
        "application": "PayFlow",
        "status": "Running"
    }

