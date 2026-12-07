from django.urls import path
from . import views

urlpatterns = [
    path("", views.customer_list, name="customer_list"),

    path(
        "export-csv/",
        views.export_customers_csv,
        name="export_customers_csv"
    ),

    path(
        "<str:customer_id>/",
        views.customer_detail,
        name="customer_detail"
    ),
]