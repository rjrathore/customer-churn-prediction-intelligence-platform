
import joblib
import pandas as pd

from pathlib import Path
from customers.models import Customer


# Load trained model
BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "ml_models" / "churn_model.pkl"
model = joblib.load(MODEL_PATH)


def predict_customer(customer_id):

    # Find customer in MySQL
    try:
        customer = Customer.objects.get(customer_id=customer_id)
    except Customer.DoesNotExist:
        print("Customer not found!")
        return None

    # Prepare customer data
    customer_data = {
        "gender": customer.gender,
        "senior_citizen": customer.senior_citizen,
        "partner": customer.partner,
        "dependents": customer.dependents,
        "tenure": customer.tenure,
        "phone_service": customer.phone_service,
        "multiple_lines": customer.multiple_lines,
        "internet_service": customer.internet_service,
        "online_security": customer.online_security,
        "online_backup": customer.online_backup,
        "device_protection": customer.device_protection,
        "tech_support": customer.tech_support,
        "streaming_tv": customer.streaming_tv,
        "streaming_movies": customer.streaming_movies,
        "contract": customer.contract,
        "paperless_billing": customer.paperless_billing,
        "payment_method": customer.payment_method,
        "monthly_charges": float(customer.monthly_charges),
        "total_charges": float(customer.total_charges)
    }

    # Convert dictionary into DataFrame
    input_data = pd.DataFrame([customer_data])

    # Predict churn
    prediction = model.predict(input_data)[0]

    # Calculate churn probability
    probability = model.predict_proba(input_data)[0][1]

    # Determine risk level
    if probability >= 0.70:
        risk_level = "High"
    elif probability >= 0.40:
        risk_level = "Medium"
    else:
        risk_level = "Low"

    # Display results
    print("\n========== CUSTOMER CHURN PREDICTION ==========")

    print("Customer ID:", customer.customer_id)
    print("Contract:", customer.contract)
    print("Tenure:", customer.tenure, "months")
    print("Monthly Charges:", customer.monthly_charges)

    print("\nChurn Prediction:",
          "Yes" if prediction == 1 else "No")

    print("Churn Probability:", round(probability * 100, 2), "%")

    print("Risk Level:", risk_level)

    print("===============================================")

    return {
        "customer_id": customer.customer_id,
        "prediction": int(prediction),
        "churn_probability": round(float(probability) * 100, 2),
        "risk_level": risk_level
    }


# Test using the first customer in the database
if __name__ == "__main__":
    first_customer = Customer.objects.first()

    if first_customer:
        predict_customer(first_customer.customer_id)
    else:
        print("No customers available!")
