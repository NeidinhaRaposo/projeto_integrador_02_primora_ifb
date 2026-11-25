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

    # Chave primária (número gerado automaticamente pelo banco); obrigatório
    id = models.AutoField(primary_key=True)
    # Código original do cliente (ex.: CLI0001); obrigatório e único
    id_cliente = models.CharField(max_length=20, unique=True)
    # Nome da empresa obrigatório
    razao_social = models.CharField(max_length=200)
    # CNPJ com máscara (ex.: 84.959.310/3413-16 = 18 caracteres); obrigatório e não valida dígitos verificadores
    cnpj_normalizado = models.CharField(max_length=18)
    # Campos opcionais:
    telefone_normalizado = models.CharField(max_length=20, null=True, blank=True)
    email = models.EmailField(null=True, blank=True)
    bairro_normalizado = models.CharField(max_length=100, null=True, blank=True)
    # CEP com máscara (ex.: 71926-750 = 9 caracteres)
    cep_normalizado = models.CharField(max_length=9, null=True, blank=True)
    # Data de cadastro obrigatório
    data_cadastro_normalizado = models.DateField()
    # Ligação com o vendedor responsável obrigatória
    # PROTECT impede apagar um vendedor que ainda tem clientes
    # related_name permite acessar os clientes a partir do vendedor (vendedor.clientes)
    vendedor = models.ForeignKey(
        Vendedor, on_delete=models.PROTECT, related_name='clientes'
    )

    # Texto usado para representar o cliente em listas e no admin
    def __str__(self):
        return self.razao_social

class Auditoria(models.Model):
    # Registro de cada alteração feita pelo ETL nos dados de um cliente
    # (valor original -> valor tratado -> motivo). Aparece só no Admin, não na API
    id = models.AutoField(primary_key=True)  # chave primária automática
    # Código do cliente (ex.: CLI0001) sem chave estrangeira para o histórico continuar existindo mesmo se o cliente for apagado
    id_cliente = models.CharField(max_length=20, db_index=True)
    # Nome do campo que foi alterado (ex.: bairro, cnpj, telefone)
    campo_alterado = models.CharField(max_length=100)
    # Valor antes e depois do tratamento (pode ser vazio ou com texto longo)
    valor_original = models.TextField(null=True, blank=True)
    valor_tratado = models.TextField(null=True, blank=True)
    # Critério ou fonte da decisão (ex.: "CEP consultado na API", "remoção de acento")
    motivo_alteracao = models.TextField()

    # Data e hora do registro da transformação
    data_registro = models.DateTimeField(auto_now_add=True, null=True)

    def __str__(self):
        # Texto mostrado na lista do Admin
        return f'{self.id_cliente} - {self.campo_alterado}'

# Armazena os registros originais da distribuidora antes do tratamento
class ClienteOriginal(models.Model):
    id_cliente = models.CharField(max_length=20, unique=True)
    dados_originais = models.JSONField()
    data_importacao = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.id_cliente


# Armazena inconsistências identificadas durante a validação dos dados
class Inconsistencia(models.Model):
    id_cliente = models.CharField(max_length=20, db_index=True)
    campo = models.CharField(max_length=100)
    valor_original = models.TextField(null=True, blank=True)
    valor_tratado = models.TextField(null=True, blank=True)
    tipo_inconsistencia = models.TextField()
    data_registro = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.id_cliente} - {self.campo}"
