from rest_framework.views import APIView, Response

from app.serializer import ClienteSerializer, VeiculoSerializer

from .models import Cliente, Veiculo


class ClienteList(APIView):
    def get(self, request):
        clientes = Cliente.objects.filter(active=True)
        serializer = ClienteSerializer(clientes, many=True)

        return Response(serializer.data)

    def post(self, request):
        serializer = ClienteSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()

            return Response(serializer.data, status=201)

        else:
            return Response(serializer.errors, status=404)


class ClienteOption(APIView):
    def get(self, request, id):
        cliente = Cliente.objects.filter(id=id).first()

        if cliente is not None:
            serializer = ClienteSerializer(cliente)

            return Response(serializer.data, status=200)
        else:
            return Response(status=404)

    def put(self, request, id):
        cliente = Cliente.objects.filter(id=id).first()

        if cliente is not None:
            serializer = ClienteSerializer(cliente, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=200)
            else:
                return Response(serializer.errors, status=400)
        else:
            return Response(status=404)

    def delete(self, request, id):
        cliente = Cliente.objects.filter(id=id).first()

        if cliente is not None:
            cliente.active = False

            cliente.save()

            return Response(data={"msg": "Cliente object deleted"}, status=200)
        else:
            return Response(status=404)


class VeiculoList(APIView):
    def get(self, request):
        veiculos = Veiculo.object.filter(owner__active=True)

        serializer = VeiculoSerializer(veiculos, many=True)

        return Response(serializer.data, status=200)

    def post(self, request):
        serializer = VeiculoSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()

            return Response(serializer.data, status=201)
        else:
            return Response(serializer.errors, status=400)


class VeiculoOptions(APIView):
    def get(self, request, placa):
        veiculo = Veiculo.object.get(owner__active=True, placa=placa)

        if veiculo is not None:
            serializer = VeiculoSerializer(veiculo)

            return Response(serializer.data, status=200)
        else:
            return Response(status=404)
