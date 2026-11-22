from django.db import migrations
# Migração que ativa a extensão "unaccent" do PostgreSQL (busca sem diferenciar acentos)
from django.contrib.postgres.operations import UnaccentExtension


class Migration(migrations.Migration):

    dependencies = [
        ('vendas', '0003_alter_cliente_cep_normalizado_and_more'),
    ]

    operations = [
        UnaccentExtension(),  # executa CREATE EXTENSION IF NOT EXISTS unaccent
    ]
