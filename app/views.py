from rest_framework import generics

from app.serializer import ClienteSerializer

from .models import Cliente


class ClienteCreate(generics.ListCreateAPIView):
    queryset = Cliente.objects.all()
    serializer_class = ClienteSerializer
