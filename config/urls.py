# Painel administrativo do Django
from django.contrib import admin
# path define uma rota; include inclui um conjunto de rotas
from django.urls import path, include
# Router que cria as rotas dos ViewSets automaticamente
from rest_framework.routers import DefaultRouter
# View pronta do DRF que recebe usuário e senha e devolve o token
from rest_framework.authtoken.views import obtain_auth_token
# Views do drf-spectacular: arquivo de schema, Swagger UI e Redoc
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularSwaggerView,
    SpectacularRedocView,
)
# ViewSets criados em vendas/views.py
from vendas.views import VendedorViewSet, ClienteViewSet

# Cria o router e registra um endereço para cada ViewSet
router = DefaultRouter()
router.register(r'vendedores', VendedorViewSet)  # /api/vendedores/
router.register(r'clientes', ClienteViewSet)     # /api/clientes/

# Lista das rotas do projeto
urlpatterns = [
    path('admin/', admin.site.urls),                     # painel administrativo
    path('api/auth/token/', obtain_auth_token),          # POST com username e password devolve o token
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),  # arquivo do schema OpenAPI
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),  # documentação interativa (Swagger UI)
    path('api/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),        # documentação em Redoc
    path('api/', include(router.urls)),               # rotas da API sob o prefixo /api/
]
