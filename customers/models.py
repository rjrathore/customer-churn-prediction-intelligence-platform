
from django.db import models


class Customer(models.Model):

    customer_id = models.CharField(
        max_length=50,
        unique=True
    )

    gender = models.CharField(
        max_length=20
    )

    senior_citizen = models.BooleanField(
        default=False
    )

    partner = models.BooleanField(
        default=False
    )

    dependents = models.BooleanField(
        default=False
    )

    tenure = models.PositiveIntegerField(
        default=0
    )

    phone_service = models.BooleanField(
        default=False
    )

    multiple_lines = models.CharField(
        max_length=50,
        blank=True
    )

    internet_service = models.CharField(
        max_length=50,
        blank=True
    )

    online_security = models.CharField(
        max_length=50,
        blank=True
    )

    online_backup = models.CharField(
        max_length=50,
        blank=True
    )

    device_protection = models.CharField(
        max_length=50,
        blank=True
    )

    tech_support = models.CharField(
        max_length=50,
        blank=True
    )

    streaming_tv = models.CharField(
        max_length=50,
        blank=True
    )

    streaming_movies = models.CharField(
        max_length=50,
        blank=True
    )

    contract = models.CharField(
        max_length=50
    )

    paperless_billing = models.BooleanField(
        default=False
    )

    payment_method = models.CharField(
        max_length=100
    )

    monthly_charges = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    total_charges = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    churn = models.BooleanField(
        default=False
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return self.customer_id
