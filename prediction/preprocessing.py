
import pandas as pd

from customers.models import Customer
from sklearn.preprocessing import LabelEncoder


def preprocess_data():

    print("Loading customer data...")

    customers = Customer.objects.all().values()

    df = pd.DataFrame(list(customers))

    # Remove unnecessary database columns
    df = df.drop(
        columns=["id", "created_at", "updated_at"],
        errors="ignore"
    )

    # Convert decimal columns to numeric
    df["monthly_charges"] = pd.to_numeric(
        df["monthly_charges"]
    )

    df["total_charges"] = pd.to_numeric(
        df["total_charges"]
    )

    # Convert boolean columns into 0 and 1
    boolean_columns = [
        "senior_citizen",
        "partner",
        "dependents",
        "phone_service",
        "paperless_billing",
        "churn"
    ]

    for column in boolean_columns:
        df[column] = df[column].astype(int)

    # Encode categorical columns
    categorical_columns = df.select_dtypes(
        include=["object", "str"]
    ).columns.tolist()

    # Customer ID is an identifier, not a predictive feature
    if "customer_id" in categorical_columns:
        categorical_columns.remove("customer_id")

    encoders = {}

    for column in categorical_columns:

        encoder = LabelEncoder()

        df[column] = encoder.fit_transform(
            df[column].astype(str)
        )

        encoders[column] = encoder

    # Remove customer ID from ML dataset
    df = df.drop(columns=["customer_id"])

    print("\nPreprocessing completed!")

    print("\nProcessed dataset:")
    print(df.head())

    print("\nDataset shape:", df.shape)

    print("\nMissing values:")
    print(df.isnull().sum())

    return df, encoders


if __name__ == "__main__":
    df, encoders = preprocess_data()
