from django.contrib import admin
from rest_framework.authtoken.models import Token
from .models import Vendedor, Cliente

@admin.register(Vendedor)
class VendedorAdmin(admin.ModelAdmin):
    list_display = ['id_vendedor', 'nome_vendedor']
    search_fields = ['nome_vendedor']


@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ['id', 'id_cliente', 'razao_social', 'cnpj_normalizado','bairro_normalizado', 'vendedor']
    search_fields = ['id_cliente', 'razao_social', 'cnpj_normalizado']
    list_filter = ['bairro_normalizado', 'vendedor']


admin.site.register(Token)