
from customers.models import Customer
from prediction.predict_customer import predict_customer
from .models import RetentionOffer


def generate_retention_offers():

    customers = Customer.objects.all()

    created_count = 0

    for customer in customers:

        # Predict using customer ID
        result = predict_customer(customer.customer_id)

        if result is None:
            continue

        probability = result["churn_probability"]
        risk_level = result["risk_level"]

        # Skip low-risk customers
        if risk_level == "Low":
            continue

        # High-risk offer
        if risk_level == "High":

            offer_title = "Special Retention Offer"
            discount = 20

            description = (
                "We value your loyalty! "
                "Get 20% discount on your next bill."
            )

        # Medium-risk offer
        else:

            offer_title = "Customer Loyalty Offer"
            discount = 10

            description = (
                "Thank you for being with us! "
                "Enjoy 10% discount on your next bill."
            )

        # Avoid duplicate pending offers
        offer, created = RetentionOffer.objects.get_or_create(
            customer=customer,
            status="Pending",
            defaults={
                "offer_title": offer_title,
                "offer_description": description,
                "discount_percentage": discount,
                "churn_probability": probability,
                "risk_level": risk_level,
            }
        )

        if created:
            created_count += 1

    return created_count
