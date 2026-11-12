# Importa o módulo de models do Django: cada classe vira uma tabela do banco
from django.db import models

# Tabela de vendedores responsáveis pelos clientes
class Vendedor(models.Model):
    # Chave primária: número gerado automaticamente pelo banco
    id_vendedor = models.AutoField(primary_key=True)
    # Nome do vendedor: texto de até 100 caracteres, obrigatório
    nome_vendedor = models.CharField(max_length=100)

    # Configurações extras: nomes que aparecem no painel admin
    class Meta:
        verbose_name = 'Vendedor'
        verbose_name_plural = 'Vendedores'

    # Texto usado para representar o vendedor em listas e no admin
    def __str__(self):
        return self.nome_vendedor

# Tabela de clientes da distribuidora
class Cliente(models.Model):
    # Chave primária: número gerado automaticamente pelo banco
    id = models.AutoField(primary_key=True)
    # Código original do cliente (ex.: CLI0001): obrigatório e não pode se repetir
    id_cliente = models.CharField(max_length=20, unique=True)
    # Nome da empresa: obrigatório
    razao_social = models.CharField(max_length=200)
    # CNPJ só com números (14 dígitos): obrigatório; não valida dígitos verificadores
    cnpj_normalizado = models.CharField(max_length=14)
    # Campos opcionais (null=True aceita vazio no banco; blank=True aceita vazio no formulário)
    telefone_normalizado = models.CharField(max_length=20, null=True, blank=True)
    email = models.EmailField(null=True, blank=True)
    bairro_normalizado = models.CharField(max_length=100, null=True, blank=True)
    cep_normalizado = models.CharField(max_length=8, null=True, blank=True)
    # Data de cadastro: obrigatória
    data_cadastro_normalizado = models.DateField()
    # Ligação com o vendedor responsável: obrigatória.
    # PROTECT impede apagar um vendedor que ainda tem clientes.
    # related_name permite acessar os clientes a partir do vendedor (vendedor.clientes)
    vendedor = models.ForeignKey(
        Vendedor, on_delete=models.PROTECT, related_name='clientes'
    )

    # Texto usado para representar o cliente em listas e no admin
    def __str__(self):
        return self.razao_social