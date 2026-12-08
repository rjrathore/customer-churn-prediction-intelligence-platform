
from django.urls import path
from . import views

urlpatterns = [
    path("", views.predict_view, name="predict"),
    path("manual/", views.manual_predict_view, name="manual_predict"),
]
