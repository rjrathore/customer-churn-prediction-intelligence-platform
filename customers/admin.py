from django.contrib import admin

# Register your models here.

from django.contrib import admin
from .models import Customer


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):

    list_display = (
        'customer_id',
        'gender',
        'tenure',
        'contract',
        'monthly_charges',
        'churn',
    )

    list_filter = (
        'gender',
        'contract',
        'churn',
        'internet_service',
    )

    search_fields = (
        'customer_id',
    )
