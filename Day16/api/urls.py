from django.urls import path
from .views import backend_status

urlpatterns = [
    path("status/", backend_status, name="backend_status"),
]
