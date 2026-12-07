
from django.contrib import admin
from django.urls import path, include
from django.views.generic.base import RedirectView

urlpatterns = [
    path(
        "",
        RedirectView.as_view(url="/customers/", permanent=False),
        name="home"
    ),
    path("admin/", admin.site.urls),
    path("prediction/", include("prediction.urls")),
    path("analytics/", include("analytics.urls")),
    path("segmentation/", include("segmentation.urls")),
    path("retention/", include("retention.urls")),
    path("customers/", include("customers.urls")),
]
