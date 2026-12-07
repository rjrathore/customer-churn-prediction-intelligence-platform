
import csv

from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse

from .models import Customer
from retention.models import RetentionOffer
from prediction.predict_customer import predict_customer


def get_filtered_customers(request):

    customers = Customer.objects.all().order_by("customer_id")

    # Search by Customer ID
    search_query = request.GET.get("search", "")

    if search_query:
        customers = customers.filter(
            customer_id__icontains=search_query
        )

    # Filter by Actual Churn Status
    churn_status = request.GET.get("churn", "")

    if churn_status == "Yes":
        customers = customers.filter(churn=True)

    elif churn_status == "No":
        customers = customers.filter(churn=False)

    # Filter by Contract Type
    contract_type = request.GET.get("contract", "")

    if contract_type:
        customers = customers.filter(contract=contract_type)

    # Calculate AI Risk and Churn Probability
    customer_list = []

    for customer in customers:

        result = predict_customer(customer.customer_id)

        customer.ai_risk_level = (
            result["risk_level"] if result else "Unknown"
        )

        customer.churn_probability = (
            result["churn_probability"] if result else 0
        )

        customer_list.append(customer)

    # Filter by AI Risk Level
    risk_level = request.GET.get("risk", "")

    if risk_level in ["High", "Medium", "Low"]:

        customer_list = [
            customer for customer in customer_list
            if customer.ai_risk_level == risk_level
        ]

    # Sort by Churn Probability
    sort_by = request.GET.get("sort", "")

    if sort_by == "highest":

        customer_list.sort(
            key=lambda customer: customer.churn_probability,
            reverse=True
        )

    elif sort_by == "lowest":

        customer_list.sort(
            key=lambda customer: customer.churn_probability
        )

    return customer_list


def customer_list(request):

    customers = get_filtered_customers(request)

    context = {
        "customers": customers,
        "search_query": request.GET.get("search", ""),
        "churn_status": request.GET.get("churn", ""),
        "contract_type": request.GET.get("contract", ""),
        "risk_level": request.GET.get("risk", ""),
        "sort_by": request.GET.get("sort", ""),
    }

    return render(
        request,
        "customers/customer_list.html",
        context
    )


def export_customers_csv(request):

    customers = get_filtered_customers(request)

    response = HttpResponse(
        content_type="text/csv"
    )

    response["Content-Disposition"] = (
        'attachment; filename="customer_churn_report.csv"'
    )

    writer = csv.writer(response)

    # CSV Column Headings
    writer.writerow([
        "Customer ID",
        "Gender",
        "Tenure",
        "Contract",
        "Monthly Charges",
        "Total Charges",
        "Actual Churn Status",
        "AI Risk Level",
        "Churn Probability (%)",
    ])

    # Customer Records
    for customer in customers:

        writer.writerow([
            customer.customer_id,
            customer.gender,
            customer.tenure,
            customer.contract,
            customer.monthly_charges,
            customer.total_charges,
            "Yes" if customer.churn else "No",
            customer.ai_risk_level,
            customer.churn_probability,
        ])

    return response


def customer_detail(request, customer_id):

    customer = get_object_or_404(
        Customer,
        customer_id=customer_id
    )

    prediction = predict_customer(customer.customer_id)

    retention_offer = RetentionOffer.objects.filter(
        customer=customer
    ).order_by("-created_at").first()

    context = {
        "customer": customer,
        "prediction": prediction,
        "retention_offer": retention_offer,
    }

    return render(
        request,
        "customers/customer_detail.html",
        context
    )
