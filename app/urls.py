from django.urls import path
from . import views


urlpatterns = [
    path("clientes/", views.ClienteList.as_view(), name="Cliente_View"),
    path(
        "clientes/<int:id>/", views.ClienteOption.as_view(), name="Cliente_Option_View"
    ),
    path("veiculos/", views.VeiculoList.as_view(), name="Veiculo_View"),
    path(
        "veiculos/<str:placa>",
        views.VeiculoOptions.as_view(),
        name="Veiculo_option_View",
    ),
]
