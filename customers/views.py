
import csv

from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from django.core.paginator import Paginator

from .models import Customer
from retention.models import RetentionOffer
from prediction.predict_customer import predict_customer


def get_filtered_customers(request):
    customers = Customer.objects.all().order_by("customer_id")

    search_query = request.GET.get("search", "").strip()

    if search_query:
        customers = customers.filter(
            customer_id__icontains=search_query
        )

    churn_status = request.GET.get("churn", "")

    if churn_status == "Yes":
        customers = customers.filter(churn=True)
    elif churn_status == "No":
        customers = customers.filter(churn=False)

    contract_type = request.GET.get("contract", "")

    if contract_type:
        customers = customers.filter(contract=contract_type)

    return customers


def customer_list(request):
    customers = get_filtered_customers(request)

    # Pagination: only 25 customers per page
    paginator = Paginator(customers, 25)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    # Calculate predictions only for current page
    for customer in page_obj.object_list:
        result = predict_customer(customer)

        customer.ai_risk_level = (
            result["risk_level"] if result else "Unknown"
        )

        customer.churn_probability = (
            result["churn_probability"] if result else 0
        )

    # AI Risk filtering applies to the current page
    risk_level = request.GET.get("risk", "")

    if risk_level in ["High", "Medium", "Low"]:
        filtered_page_customers = [
            customer for customer in page_obj.object_list
            if customer.ai_risk_level == risk_level
        ]
    else:
        filtered_page_customers = page_obj.object_list

    # Sorting applies to the current page
    sort_by = request.GET.get("sort", "")

    if sort_by == "highest":
        filtered_page_customers = sorted(
            filtered_page_customers,
            key=lambda customer: customer.churn_probability,
            reverse=True
        )
    elif sort_by == "lowest":
        filtered_page_customers = sorted(
            filtered_page_customers,
            key=lambda customer: customer.churn_probability
        )

    context = {
        "customers": filtered_page_customers,
        "page_obj": page_obj,
        "search_query": request.GET.get("search", ""),
        "churn_status": request.GET.get("churn", ""),
        "contract_type": request.GET.get("contract", ""),
        "risk_level": risk_level,
        "sort_by": sort_by,
    }

    return render(
        request,
        "customers/customer_list.html",
        context
    )


def export_customers_csv(request):
    customers = get_filtered_customers(request)

    response = HttpResponse(content_type="text/csv")
    response["Content-Disposition"] = (
        'attachment; filename="customer_churn_report.csv"'
    )

    writer = csv.writer(response)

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

    # Export all matching customers, without dashboard pagination
    for customer in customers.iterator(chunk_size=100):

        result = predict_customer(customer)

        writer.writerow([
            customer.customer_id,
            customer.gender,
            customer.tenure,
            customer.contract,
            customer.monthly_charges,
            customer.total_charges,
            "Yes" if customer.churn else "No",
            result["risk_level"] if result else "Unknown",
            result["churn_probability"] if result else 0,
        ])

    return response


def customer_detail(request, customer_id):
    customer = get_object_or_404(
        Customer,
        customer_id=customer_id
    )

    prediction = predict_customer(customer)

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
