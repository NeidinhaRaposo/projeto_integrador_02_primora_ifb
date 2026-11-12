# Painel administrativo do Django
from django.contrib import admin
# path define uma rota; include inclui um conjunto de rotas
from django.urls import path, include
# Router que cria as rotas dos ViewSets automaticamente
from rest_framework.routers import DefaultRouter
# ViewSets criados em vendas/views.py
from vendas.views import VendedorViewSet, ClienteViewSet

# Cria o router e registra um endereço para cada ViewSet
router = DefaultRouter()
router.register(r'vendedores', VendedorViewSet)  # /api/vendedores/
router.register(r'clientes', ClienteViewSet)     # /api/clientes/

# Lista das rotas do projeto
urlpatterns = [
    path('admin/', admin.site.urls),        # painel administrativo
    path('api/', include(router.urls)),     # rotas da API sob o prefixo /api/
]
