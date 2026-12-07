
from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Avg
from .models import RetentionOffer


def retention_dashboard(request):

    offers = RetentionOffer.objects.select_related(
        "customer"
    ).all().order_by("-churn_probability")

    total_offers = offers.count()

    high_risk = offers.filter(
        risk_level="High"
    ).count()

    medium_risk = offers.filter(
        risk_level="Medium"
    ).count()

    pending_offers = offers.filter(
        status="Pending"
    ).count()

    accepted_offers = offers.filter(
        status="Accepted"
    ).count()

    rejected_offers = offers.filter(
        status="Rejected"
    ).count()

    average_discount = offers.aggregate(
        Avg("discount_percentage")
    )["discount_percentage__avg"] or 0

    context = {
        "offers": offers[:100],
        "total_offers": total_offers,
        "high_risk": high_risk,
        "medium_risk": medium_risk,
        "pending_offers": pending_offers,
        "accepted_offers": accepted_offers,
        "rejected_offers": rejected_offers,
        "average_discount": round(average_discount, 2),
    }

    return render(
        request,
        "retention/dashboard.html",
        context
    )


def update_offer_status(request, offer_id):

    if request.method == "POST":

        offer = get_object_or_404(
            RetentionOffer,
            id=offer_id
        )

        new_status = request.POST.get("status")

        if new_status in ["Accepted", "Rejected", "Pending"]:
            offer.status = new_status
            offer.save()

    return redirect("retention_dashboard")
