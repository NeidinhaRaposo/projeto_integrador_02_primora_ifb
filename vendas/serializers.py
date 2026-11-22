# Importa as ferramentas do DRF que convertem as tabelas em JSON (e o contrário)
from rest_framework import serializers
# Importa os models que serão convertidos
from .models import Vendedor, Cliente

# Converte Vendedor em JSON e valida os dados recebidos
class VendedorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vendedor
        fields = '__all__' # expõe todos os campos do model

# Converte Cliente em JSON e valida os dados recebidos
class ClienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cliente
        fields = '__all__' # expõe todos os campos do model
