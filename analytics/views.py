
import joblib
import pandas as pd

from pathlib import Path

from django.conf import settings
from django.shortcuts import render
from django.db.models import Count, Q

from customers.models import Customer


# Load trained ML model
MODEL_PATH = Path(settings.BASE_DIR) / "ml_models" / "churn_model.pkl"
model = joblib.load(MODEL_PATH)


def dashboard(request):

    # Customer statistics
    total_customers = Customer.objects.count()

    churned_customers = Customer.objects.filter(
        churn=True
    ).count()

    active_customers = total_customers - churned_customers

    churn_rate = (
        (churned_customers / total_customers) * 100
        if total_customers else 0
    )

    # Predict risk for all customers
    customer_records = list(
        Customer.objects.all().values(
            "customer_id",
            "gender",
            "senior_citizen",
            "partner",
            "dependents",
            "tenure",
            "phone_service",
            "multiple_lines",
            "internet_service",
            "online_security",
            "online_backup",
            "device_protection",
            "tech_support",
            "streaming_tv",
            "streaming_movies",
            "contract",
            "paperless_billing",
            "payment_method",
            "monthly_charges",
            "total_charges"
        )
    )

    high_risk_customers = 0

    if customer_records:

        customer_df = pd.DataFrame(customer_records)

        customer_df = customer_df.drop(
            columns=["customer_id"]
        )

        customer_df["monthly_charges"] = pd.to_numeric(
            customer_df["monthly_charges"]
        )

        customer_df["total_charges"] = pd.to_numeric(
            customer_df["total_charges"]
        )

        probabilities = model.predict_proba(customer_df)[:, 1]

        high_risk_customers = int(
            (probabilities >= 0.70).sum()
        )

    # Contract-wise customer counts
    contract_data = Customer.objects.values(
        "contract"
    ).annotate(
        total=Count("id"),
        churned=Count("id", filter=Q(churn=True))
    ).order_by("contract")

    contract_labels = []
    contract_churn_rates = []

    for item in contract_data:

        contract_labels.append(item["contract"])

        rate = (
            item["churned"] / item["total"] * 100
            if item["total"] else 0
        )

        contract_churn_rates.append(round(rate, 2))

    context = {
        "total_customers": total_customers,
        "churned_customers": churned_customers,
        "active_customers": active_customers,
        "churn_rate": round(churn_rate, 2),
        "high_risk_customers": high_risk_customers,
        "contract_labels": contract_labels,
        "contract_churn_rates": contract_churn_rates,
    }

    return render(
        request,
        "analytics/dashboard.html",
        context
    )
