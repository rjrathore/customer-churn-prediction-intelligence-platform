
from django.urls import path
from . import views

urlpatterns = [
    path(
        "",
        views.retention_dashboard,
        name="retention_dashboard"
    ),

    path(
        "update-status/<int:offer_id>/",
        views.update_offer_status,
        name="update_offer_status"
    ),
]
