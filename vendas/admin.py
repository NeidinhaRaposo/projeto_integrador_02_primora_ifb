# Importa o painel administrativo do Django
from django.contrib import admin
# Importa o model de Token (usado no login da API) para vê-lo no admin
from rest_framework.authtoken.models import Token
# Importa os models criados em models.py
from .models import Vendedor, Cliente

# Registra Vendedor no admin e define como ele aparece
@admin.register(Vendedor)
class VendedorAdmin(admin.ModelAdmin):
    # Colunas exibidas na listagem
    list_display = ['id_vendedor', 'nome_vendedor']
    # Campos usados na caixa de busca
    search_fields = ['nome_vendedor']

# Registra Cliente no admin e define como ele aparece
@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    # Colunas exibidas na listagem
    list_display = ['id', 'id_cliente', 'razao_social', 'cnpj_normalizado','bairro_normalizado', 'vendedor']
    # Campos usados na caixa de busca
    search_fields = ['id_cliente', 'razao_social', 'cnpj_normalizado']
    # Filtros disponíveis na lateral
    list_filter = ['bairro_normalizado', 'vendedor']

# Registra a tabela de tokens no admin
admin.site.register(Token)
