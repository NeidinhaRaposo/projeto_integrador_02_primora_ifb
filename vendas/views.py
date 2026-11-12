# Atalho que devolve erro 404 se o objeto não existir
from django.shortcuts import get_object_or_404
# ViewSets do DRF: entregam o CRUD pronto
from rest_framework import viewsets
# Decorador para criar rotas extras dentro de um ViewSet
from rest_framework.decorators import action
# Objeto usado para devolver a resposta da API
from rest_framework.response import Response
# Permite filtrar pela URL
from django_filters.rest_framework import DjangoFilterBackend
from .models import Vendedor, Cliente
from .serializers import VendedorSerializer, ClienteSerializer


# CRUD de vendedores: listar, consultar, criar, editar e excluir
class VendedorViewSet(viewsets.ModelViewSet):
    queryset = Vendedor.objects.all().order_by('id_vendedor')  # dados usados, em ordem
    serializer_class = VendedorSerializer  # conversor para JSON

    # Rota extra: /api/vendedores/{id}/clientes/
    @action(detail=True, methods=['get'])
    def clientes(self, request, pk=None):
        vendedor = self.get_object()  # busca o vendedor pelo id (404 se não existir)
        clientes = vendedor.clientes.all().order_by('id')  # clientes desse vendedor
        serializer = ClienteSerializer(clientes, many=True)  # many=True: é uma lista
        return Response(serializer.data)


# CRUD de clientes: listar, consultar, criar, editar e excluir
class ClienteViewSet(viewsets.ModelViewSet):
    queryset = Cliente.objects.all().order_by('id')  # dados usados, em ordem
    serializer_class = ClienteSerializer  # conversor para JSON
    filter_backends = [DjangoFilterBackend]  # ativa os filtros pela URL
    # Campos que podem ser filtrados
    filterset_fields = ['id_cliente', 'bairro_normalizado', 'vendedor', 'cnpj_normalizado']

    # Rota extra: /api/clientes/bairro/{nome}/
    @action(detail=False, methods=['get'], url_path=r'bairro/(?P<nome>[^/]+)')
    def por_bairro(self, request, nome=None):
        # iexact: compara sem diferenciar maiúsculas de minúsculas
        clientes = Cliente.objects.filter(bairro_normalizado__iexact=nome).order_by('id')
        serializer = self.get_serializer(clientes, many=True)
        return Response(serializer.data)

    # Rota extra: /api/clientes/vendedor/{id}/
    @action(detail=False, methods=['get'], url_path=r'vendedor/(?P<vendedor_id>[0-9]+)')
    def por_vendedor(self, request, vendedor_id=None):
        # Devolve 404 se o vendedor não existir
        vendedor = get_object_or_404(Vendedor, pk=vendedor_id)
        clientes = Cliente.objects.filter(vendedor=vendedor).order_by('id')
        serializer = self.get_serializer(clientes, many=True)
        return Response(serializer.data)