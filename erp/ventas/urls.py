from django.urls import path
from .views import acta_nueva

urlpatterns = [
    path("actas/nueva/", acta_nueva, name="acta_nueva"),
]
