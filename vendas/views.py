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
# Erro que o Django lança ao tentar apagar algo protegido (on_delete=PROTECT)
from django.db.models import ProtectedError
# Códigos de status HTTP com nomes legíveis (ex.: status.HTTP_409_CONFLICT)
from rest_framework import status
# Ferramentas do drf-spectacular para descrever as rotas na documentação
from drf_spectacular.utils import extend_schema, OpenApiParameter
from .models import Vendedor, Cliente
from .serializers import VendedorSerializer, ClienteSerializer


# CRUD de vendedores. Consulta liberada; criar, editar e excluir exigem token
class VendedorViewSet(viewsets.ModelViewSet):
    queryset = Vendedor.objects.all().order_by('id_vendedor')  # dados usados, em ordem
    serializer_class = VendedorSerializer  # conversor para JSON
    # tratamento de exceções para vendedores que ainda têm clientes
    def destroy(self, request, *args, **kwargs):
        try:
            # tenta excluir normalmente
            return super().destroy(request, *args, **kwargs)
        except ProtectedError:
            # se o vendedor tiver clientes vinculados devolve uma mensagem e um código 409 (conflito)
            return Response(
                {'detail': 'Não é possível excluir este vendedor porque ele possui clientes vinculados. Exclua ou transfira os clientes antes de excluir o vendedor.'},
                status=status.HTTP_409_CONFLICT,
            )

    # Rota extra: /api/vendedores/{id}/clientes/
    @extend_schema(
        summary='Listar os clientes de um vendedor',
        responses=ClienteSerializer(many=True),  # a resposta é uma lista de clientes
    )
    @action(detail=True, methods=['get'])
    def clientes(self, request, pk=None):
        vendedor = self.get_object()  # busca o vendedor pelo id (404 se não existir)
        clientes = vendedor.clientes.all().order_by('id')  # clientes desse vendedor
        serializer = ClienteSerializer(clientes, many=True)  # many=True: é uma lista
        return Response(serializer.data)


# CRUD de clientes. Consulta liberada; criar, editar e excluir exigem token
class ClienteViewSet(viewsets.ModelViewSet):
    queryset = Cliente.objects.all().order_by('id')  # dados usados, em ordem
    serializer_class = ClienteSerializer  # conversor para JSON
    filter_backends = [DjangoFilterBackend]  # ativa os filtros pela URL
    # Campos que podem ser filtrados
    filterset_fields = ['id_cliente', 'bairro_normalizado', 'vendedor', 'cnpj_normalizado']

    # Rota extra: /api/clientes/bairro/{nome}/
    @extend_schema(
        summary='Listar os clientes de um bairro',
        parameters=[OpenApiParameter(
            'nome', str, OpenApiParameter.PATH,
            description='Nome do bairro ou parte dele, sem diferenciar maiúsculas de minúsculas',
        )],
        responses=ClienteSerializer(many=True),
    )
    @action(
        filter_backends=[],
        detail=False,
        methods=['get'],
        url_path=r'bairro/(?P<nome>[^/]+)'
        )
    def por_bairro(self, request, nome=None):
        # unaccent: ignora acentos (extensão do PostgreSQL)
        # icontains: busca clientes cujo bairro CONTÉM o texto, sem diferenciar maiúsculas
        clientes = Cliente.objects.filter(bairro_normalizado__unaccent__icontains=nome).order_by('id')
        serializer = self.get_serializer(clientes, many=True)
        return Response(serializer.data)

    # Rota extra: /api/clientes/vendedor/{id}/
    @extend_schema(
        summary='Listar os clientes de um vendedor',
        parameters=[OpenApiParameter(
            'vendedor_id', int, OpenApiParameter.PATH,
            description='Número (id_vendedor) do vendedor',
        )],
        responses=ClienteSerializer(many=True),
    )
    @action(
        filter_backends=[],
        detail=False,
        methods=['get'],
        url_path=r'vendedor/(?P<vendedor_id>[0-9]+)'
    )
    def por_vendedor(self, request, vendedor_id=None):
        # Devolve 404 se o vendedor não existir
        vendedor = get_object_or_404(Vendedor, pk=vendedor_id)
        clientes = Cliente.objects.filter(vendedor=vendedor).order_by('id')
        serializer = self.get_serializer(clientes, many=True)
        return Response(serializer.data)
