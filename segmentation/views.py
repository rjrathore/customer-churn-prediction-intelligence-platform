import pandas as pd

from django.conf import settings
from django.shortcuts import render
from customers.models import Customer
from pathlib import Path



def segmentation_dashboard(request):

    csv_path = settings.BASE_DIR / "customer_segments.csv"

    if not csv_path.exists():
        return render(request, "segmentation/dashboard.html", {
            "error": "Segmentation file not found. Please run the K-Means model first."
        })

    # Load customer segments
    df = pd.read_csv(csv_path)

    # Calculate segment statistics
    segment_summary = (
        df.groupby("segment")
        .agg(
            customer_count=("customer_id", "count")
        )
        .reset_index()
    )

    # Fetch customer details from MySQL
    customer_data = Customer.objects.filter(
        customer_id__in=df["customer_id"].tolist()
    ).values(
        "customer_id",
        "gender",
        "tenure",
        "monthly_charges",
        "total_charges"
    )

    customer_df = pd.DataFrame(list(customer_data))

    # Merge customer details with segment assignments
    merged_df = df.merge(
        customer_df,
        on="customer_id",
        how="left"
    )

    # Segment-wise average values
    averages = (
        merged_df.groupby("segment")
        .agg(
            average_tenure=("tenure", "mean"),
            average_monthly_charges=("monthly_charges", "mean"),
            average_total_charges=("total_charges", "mean")
        )
        .round(2)
        .reset_index()
    )

    # Combine counts and averages
    summary = segment_summary.merge(
        averages,
        on="segment"
    )

    summary = summary.to_dict("records")

    # Customer table
    customers = merged_df.head(50).to_dict("records")

    context = {
        "total_customers": len(df),
        "total_segments": df["segment"].nunique(),
        "summary": summary,
        "customers": customers,
        "chart_labels": list(
            segment_summary["segment"].astype(str)
        ),
        "chart_values": list(
            segment_summary["customer_count"]
        )
    }

    return render(
        request,
        "segmentation/dashboard.html",
        context
    )
