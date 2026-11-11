from django.db import models

class Vendedor(models.Model):
    id_vendedor = models.AutoField(primary_key=True)
    nome_vendedor = models.CharField(max_length=100)

    class Meta:
        verbose_name = 'Vendedor'
        verbose_name_plural = 'Vendedores'

    def __str__(self):
        return self.nome_vendedor


class Cliente(models.Model):
    id = models.AutoField(primary_key=True)
    id_cliente = models.CharField(max_length=20, unique=True)
    razao_social = models.CharField(max_length=200)
    cnpj_normalizado = models.CharField(max_length=14)
    telefone_normalizado = models.CharField(max_length=20, null=True, blank=True)
    email = models.EmailField(null=True, blank=True)
    bairro_normalizado = models.CharField(max_length=100, null=True, blank=True)
    cep_normalizado = models.CharField(max_length=8, null=True, blank=True)
    data_cadastro_normalizado = models.DateField()
    vendedor = models.ForeignKey(
        Vendedor, on_delete=models.PROTECT, related_name='clientes'
    )

    def __str__(self):
        return self.razao_social