import os
import sys
from pathlib import Path

import django
import pandas as pd

# Configuração independente do computador utilizado
BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from django.db import transaction
from vendas.models import (
    Vendedor,
    Cliente,
    ClienteOriginal,
    Auditoria,
    Inconsistencia,
)

DADOS = BASE_DIR / "dados"
TRATADOS = DADOS / "tratados"


def ler_csv(caminho):
    return pd.read_csv(
        caminho,
        sep=";",
        dtype=str,
        encoding="utf-8-sig",
        keep_default_na=False,
    )


def importar_originais():
    dados = ler_csv(
        DADOS / "02-clientes_distribuidora_vetor.csv"
    )

    for registro in dados.to_dict("records"):
        ClienteOriginal.objects.get_or_create(
            id_cliente=registro["id_cliente"],
            defaults={"dados_originais": registro},
        )


def importar_clientes():
    dados = ler_csv(TRATADOS / "clientes_tratados.csv")

    for registro in dados.to_dict("records"):
        vendedor, _ = Vendedor.objects.get_or_create(
            nome_vendedor=registro["vendedor_responsavel"]
        )

        Cliente.objects.get_or_create(
            id_cliente=registro["id_cliente"],
            defaults={
                "razao_social": registro["razao_social"],
                "cnpj_normalizado": (
                    registro["cnpj"]
                    .replace(".", "")
                    .replace("/", "")
                    .replace("-", "")
                ),
                "telefone_normalizado": registro["telefone"] or None,
                "email": registro["email"] or None,
                "bairro_normalizado": registro["bairro_informado"] or None,
                "cep_normalizado": registro["cep"].replace("-", "") or None,
                "data_cadastro_normalizado": pd.to_datetime(
                    registro["data_cadastro"]
                ).date(),
                "vendedor": vendedor,
            },
        )


def importar_auditoria():
    dados = ler_csv(TRATADOS / "auditoria_tratamento.csv")

    for registro in dados.to_dict("records"):
        Auditoria.objects.get_or_create(
            id_cliente=registro["id_cliente"],
            campo_alterado=registro["campo_alterado"],
            valor_original=registro["valor_original"] or None,
            valor_tratado=registro["valor_tratado"] or None,
            motivo_alteracao=registro["motivo_alteracao"],
        )


def registrar_inconsistencia(
    id_cliente,
    campo,
    valor_original,
    valor_tratado,
    tipo,
):
    Inconsistencia.objects.get_or_create(
        id_cliente=id_cliente,
        campo=campo,
        valor_original=valor_original or None,
        valor_tratado=valor_tratado or None,
        tipo_inconsistencia=tipo,
    )


def importar_inconsistencias():
    dados = ler_csv(TRATADOS / "auditoria_inconsistencias.csv")

    for registro in dados.to_dict("records"):
        registrar_inconsistencia(
            registro["id_cliente"],
            registro["campo"],
            registro["valor_original"],
            registro["valor_tratado"],
            registro["tipo_inconsistencia"],
        )

    dados = ler_csv(TRATADOS / "auditoria_cnpjs.csv")

    for registro in dados.to_dict("records"):
        registrar_inconsistencia(
            registro["id_cliente"],
            "cnpj",
            registro["cnpj"],
            None,
            registro["tipo_inconsistencia"],
        )

    dados = ler_csv(TRATADOS / "auditoria_emails.csv")

    for registro in dados.to_dict("records"):
        registrar_inconsistencia(
            registro["id_cliente"],
            "email",
            registro["email"],
            None,
            registro["tipo_inconsistencia"]
            + " - "
            + registro["observacao"],
        )

def importar_auditoria_enderecos():
    dados = ler_csv(TRATADOS / "auditoria_enderecos.csv")

    for registro in dados.to_dict("records"):
        if registro["situacao_cep"] != "cep_encontrado":
            registrar_inconsistencia(
                registro["id_cliente"],
                "cep",
                registro["cep"],
                None,
                registro["situacao_cep"]
                + " - "
                + registro["motivo_analise"],
            )

        elif registro["analise_bairro"] in (
            "possivel_conflito_localizacao",
            "verificar_nomenclatura_ou_detalhamento",
        ):
            registrar_inconsistencia(
                registro["id_cliente"],
                "bairro",
                registro["bairro_informado"],
                registro["bairro"],
                registro["analise_bairro"]
                + " - "
                + registro["motivo_analise"],
            )

@transaction.atomic
def main():
    importar_originais()
    importar_clientes()
    importar_auditoria()
    importar_inconsistencias()
    importar_auditoria_enderecos()

    print("\n=== INTEGRAÇÃO POSTGRESQL ===")
    print(f"Vendedores: {Vendedor.objects.count()}")
    print(f"Clientes originais: {ClienteOriginal.objects.count()}")
    print(f"Clientes tratados: {Cliente.objects.count()}")
    print(f"Transformações: {Auditoria.objects.count()}")
    print(f"Inconsistências: {Inconsistencia.objects.count()}")
    print("\nIntegração concluída com sucesso!")


if __name__ == "__main__":
    main()