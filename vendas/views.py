from rest_framework import viewsets
from django_filters.rest_framework import DjangoFilterBackend
from .models import Vendedor, Cliente
from .serializers import VendedorSerializer, ClienteSerializer


class VendedorViewSet(viewsets.ModelViewSet):
    queryset = Vendedor.objects.all().order_by('id_vendedor')
    serializer_class = VendedorSerializer

class ClienteViewSet(viewsets.ModelViewSet):
    queryset = Cliente.objects.all().order_by('id')
    serializer_class = ClienteSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['id_cliente', 'bairro_normalizado', 'vendedor', 'cnpj_normalizado']
