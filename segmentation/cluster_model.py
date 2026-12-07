
import pandas as pd
import joblib
from pathlib import Path

from customers.models import Customer
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans


BASE_DIR = Path.cwd()
MODEL_DIR = BASE_DIR / "ml_models"
MODEL_DIR.mkdir(exist_ok=True)


def create_segments():
    print("Loading customer data...")

    customers = Customer.objects.all().values(
        "customer_id",
        "tenure",
        "monthly_charges",
        "total_charges"
    )

    df = pd.DataFrame(list(customers))

    if df.empty:
        print("No customers found!")
        return

    features = df[
        ["tenure", "monthly_charges", "total_charges"]
    ].copy()

    for column in features.columns:
        features[column] = pd.to_numeric(
            features[column], errors="coerce"
        )

    features = features.fillna(features.median())

    print("Scaling customer data...")

    scaler = StandardScaler()
    scaled_features = scaler.fit_transform(features)

    print("Applying K-Means clustering...")

    kmeans = KMeans(
        n_clusters=4,
        random_state=42,
        n_init=10
    )

    clusters = kmeans.fit_predict(scaled_features)

    df["segment"] = clusters

    print("\nCustomer Segment Distribution:")
    print(df["segment"].value_counts().sort_index())

    print("\nSegment Analysis:")
    print(
        df.groupby("segment")[
            ["tenure", "monthly_charges", "total_charges"]
        ].mean().round(2)
    )

    joblib.dump(scaler, MODEL_DIR / "customer_scaler.pkl")
    joblib.dump(kmeans, MODEL_DIR / "customer_kmeans.pkl")

    df[["customer_id", "segment"]].to_csv(
        BASE_DIR / "customer_segments.csv",
        index=False
    )

    print("\nSegmentation completed successfully!")
    print("Saved: ml_models/customer_scaler.pkl")
    print("Saved: ml_models/customer_kmeans.pkl")
    print("Saved: customer_segments.csv")


if __name__ == "__main__":
    create_segments()
