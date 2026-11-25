# Importa o painel administrativo do Django
from django.contrib import admin
# Importa os models criados em models.py
from .models import Vendedor, Cliente, Auditoria, ClienteOriginal, Inconsistencia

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

# Registra Auditoria no admin e define como ela aparece
@admin.register(Auditoria)
class AuditoriaAdmin(admin.ModelAdmin):
    # Colunas exibidas na listagem
    list_display = ['id', 'id_cliente', 'campo_alterado', 'valor_original', 'valor_tratado']
    # Campos usados na caixa de busca
    search_fields = ['id_cliente', 'campo_alterado', 'motivo_alteracao']
    # Filtro disponível na lateral, por tipo de alteração
    list_filter = ['campo_alterado']

# Registra os dados originais no painel administrativo
@admin.register(ClienteOriginal)
class ClienteOriginalAdmin(admin.ModelAdmin):
    list_display = ['id_cliente', 'data_importacao']
    search_fields = ['id_cliente']
    readonly_fields = ['id_cliente', 'dados_originais', 'data_importacao']

# Registra as inconsistências no painel administrativo
@admin.register(Inconsistencia)
class InconsistenciaAdmin(admin.ModelAdmin):
    list_display = ['id_cliente', 'campo', 'tipo_inconsistencia', 'data_registro']
    search_fields = ['id_cliente', 'campo', 'tipo_inconsistencia']
    list_filter = ['campo']