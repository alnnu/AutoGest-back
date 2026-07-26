from rest_framework import serializers
from .models import Cliente, Veiculo


class ClienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cliente
        fields = "__all__"


class VeiculoSerializer(serializers.ModelSerializer):
    owner = ClienteSerializer(read_only=True)

    class Meta:
        model = Veiculo
        fields = "__all__"

    def validate_owner(self, value):
        if not value.active:
            raise serializers.ValidationError("Cliente must be a active")

        return value
