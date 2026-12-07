
from django.contrib import admin
from .models import RetentionOffer


@admin.register(RetentionOffer)
class RetentionOfferAdmin(admin.ModelAdmin):

    list_display = (
        "customer",
        "offer_title",
        "risk_level",
        "churn_probability",
        "discount_percentage",
        "status",
        "created_at",
    )

    list_filter = (
        "risk_level",
        "status",
    )

    search_fields = (
        "customer__customer_id",
        "offer_title",
    )

    ordering = ("-churn_probability",)
