from django.urls import path
from . import views


urlpatterns = [
    path("clientes/", views.ClienteCreate.as_view(), name="Cliente_create_View")
]
