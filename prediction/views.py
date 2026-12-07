
import joblib
import pandas as pd

from django.conf import settings
from django.shortcuts import render

from pathlib import Path
from customers.models import Customer


# Load the trained ML model
MODEL_PATH = Path(settings.BASE_DIR) / "ml_models" / "churn_model.pkl"
model = joblib.load(MODEL_PATH)


def predict_view(request):

    result = None
    error = None

    if request.method == "POST":

        customer_id = request.POST.get("customer_id", "").strip()

        try:
            customer = Customer.objects.get(
                customer_id=customer_id
            )

            # Prepare customer data in the same format used during training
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

            input_data = pd.DataFrame([customer_data])

            # Generate prediction
            prediction = int(model.predict(input_data)[0])

            probability = float(
                model.predict_proba(input_data)[0][1]
            )

            # Determine risk level
            if probability >= 0.70:
                risk_level = "High"
            elif probability >= 0.40:
                risk_level = "Medium"
            else:
                risk_level = "Low"

            result = {
                "customer": customer,
                "prediction": "Yes" if prediction == 1 else "No",
                "probability": round(probability * 100, 2),
                "risk_level": risk_level
            }

        except Customer.DoesNotExist:
            error = "Customer ID not found. Please enter a valid Customer ID."

    return render(
        request,
        "prediction/predict.html",
        {
            "result": result,
            "error": error
        }
    )
