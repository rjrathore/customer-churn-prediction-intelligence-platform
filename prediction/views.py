
from django.conf import settings
from django.shortcuts import render
from pathlib import Path
import joblib

from customers.models import Customer
from .predict_customer import predict_customer, predict_customer_data


# Load trained model for existing Customer ID prediction
MODEL_PATH = Path(settings.BASE_DIR) / "ml_models" / "churn_model.pkl"
model = joblib.load(MODEL_PATH)


def predict_view(request):

    result = None
    error = None

    if request.method == "POST":

        customer_id = request.POST.get("customer_id", "").strip()

        try:
            customer = Customer.objects.get(customer_id=customer_id)

            prediction_result = predict_customer(customer)

            result = {
                "customer": customer,
                "prediction": "Yes" if prediction_result["prediction"] == 1 else "No",
                "probability": prediction_result["churn_probability"],
                "risk_level": prediction_result["risk_level"]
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


def manual_predict_view(request):

    result = None
    error = None

    if request.method == "POST":

        try:
            customer_data = {
                "gender": request.POST["gender"],
                "senior_citizen": request.POST["senior_citizen"] == "Yes",
                "partner": request.POST["partner"] == "Yes",
                "dependents": request.POST["dependents"] == "Yes",
                "tenure": int(request.POST["tenure"]),
                "phone_service": request.POST["phone_service"] == "Yes",
                "multiple_lines": request.POST["multiple_lines"],
                "internet_service": request.POST["internet_service"],
                "online_security": request.POST["online_security"],
                "online_backup": request.POST["online_backup"],
                "device_protection": request.POST["device_protection"],
                "tech_support": request.POST["tech_support"],
                "streaming_tv": request.POST["streaming_tv"],
                "streaming_movies": request.POST["streaming_movies"],
                "contract": request.POST["contract"],
                "paperless_billing": request.POST["paperless_billing"] == "Yes",
                "payment_method": request.POST["payment_method"],
                "monthly_charges": float(request.POST["monthly_charges"]),
                "total_charges": float(request.POST["total_charges"])
            }

            if customer_data["tenure"] < 0:
                raise ValueError("Tenure cannot be negative.")

            if customer_data["monthly_charges"] < 0 or customer_data["total_charges"] < 0:
                raise ValueError("Charges cannot be negative.")

            prediction_result = predict_customer_data(customer_data)

            result = {
                "prediction": "Yes" if prediction_result["prediction"] == 1 else "No",
                "probability": prediction_result["churn_probability"],
                "risk_level": prediction_result["risk_level"]
            }

        except (KeyError, ValueError, TypeError):
            error = "Please enter valid customer details. Check all fields and numeric values."

    return render(
        request,
        "prediction/manual_predict.html",
        {
            "result": result,
            "error": error
        }
    )
