from django.urls import path
from . import views


urlpatterns = [

    path(
        "api/telemetry/",
        views.telemetry
    ),

    path(
        "api/alerts/",
        views.alerts
    ),

    path(
        "api/alerts/<int:id>/",
        views.delete_alert
    ),

]