
from django.urls import path
from . import views

urlpatterns = [
    path(
        "",
        views.segmentation_dashboard,
        name="segmentation_dashboard"
    ),
]
