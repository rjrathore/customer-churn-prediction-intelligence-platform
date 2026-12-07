
from django.db import models
from customers.models import Customer


class RetentionOffer(models.Model):

    customer = models.ForeignKey(
        Customer,
        on_delete=models.CASCADE,
        related_name="retention_offers"
    )

    offer_title = models.CharField(max_length=200)

    offer_description = models.TextField()

    discount_percentage = models.PositiveIntegerField(default=0)

    churn_probability = models.FloatField(default=0)

    risk_level = models.CharField(
        max_length=20,
        choices=[
            ("High", "High"),
            ("Medium", "Medium"),
            ("Low", "Low"),
        ]
    )

    status = models.CharField(
        max_length=20,
        choices=[
            ("Pending", "Pending"),
            ("Accepted", "Accepted"),
            ("Rejected", "Rejected"),
        ],
        default="Pending"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.customer.customer_id} - {self.offer_title}"
