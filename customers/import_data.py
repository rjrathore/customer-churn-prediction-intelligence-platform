
import pandas as pd
from decimal import Decimal
from pathlib import Path
from django.db import transaction

from customers.models import Customer


# Locate CSV dataset
BASE_DIR = Path.cwd()
CSV_PATH = BASE_DIR / "dataset" / "Telco-Customer-Churn.csv"


def convert_yes_no(value):
    """Convert Yes/No values into True/False."""
    return str(value).strip().lower() == "yes"


def import_customers():

    print("Reading CSV dataset...")

    df = pd.read_csv(CSV_PATH)

    # Clean column names and missing values
    df.columns = df.columns.str.strip()

    df["TotalCharges"] = pd.to_numeric(
        df["TotalCharges"], errors="coerce"
    ).fillna(0)

    df["MonthlyCharges"] = pd.to_numeric(
        df["MonthlyCharges"], errors="coerce"
    ).fillna(0)

    df["tenure"] = pd.to_numeric(
        df["tenure"], errors="coerce"
    ).fillna(0)

    imported = 0

    print("Importing customer records...")

    with transaction.atomic():

        for _, row in df.iterrows():

            Customer.objects.update_or_create(
                customer_id=str(row["customerID"]).strip(),

                defaults={
                    "gender": str(row["gender"]),
                    "senior_citizen": bool(int(row["SeniorCitizen"])),
                    "partner": convert_yes_no(row["Partner"]),
                    "dependents": convert_yes_no(row["Dependents"]),
                    "tenure": int(row["tenure"]),

                    "phone_service": convert_yes_no(row["PhoneService"]),
                    "multiple_lines": str(row["MultipleLines"]),
                    "internet_service": str(row["InternetService"]),
                    "online_security": str(row["OnlineSecurity"]),
                    "online_backup": str(row["OnlineBackup"]),
                    "device_protection": str(row["DeviceProtection"]),
                    "tech_support": str(row["TechSupport"]),
                    "streaming_tv": str(row["StreamingTV"]),
                    "streaming_movies": str(row["StreamingMovies"]),

                    "contract": str(row["Contract"]),
                    "paperless_billing": convert_yes_no(
                        row["PaperlessBilling"]
                    ),
                    "payment_method": str(row["PaymentMethod"]),

                    "monthly_charges": Decimal(
                        str(row["MonthlyCharges"])
                    ),
                    "total_charges": Decimal(
                        str(row["TotalCharges"])
                    ),

                    "churn": convert_yes_no(row["Churn"]),
                }
            )

            imported += 1

            if imported % 1000 == 0:
                print(f"{imported} records processed...")

    print("\nImport completed successfully!")
    print("Total records processed:", imported)
    print("Total customers in database:", Customer.objects.count())


import_customers()
