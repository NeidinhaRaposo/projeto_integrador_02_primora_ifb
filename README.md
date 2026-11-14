
# Projeto Integrador 02 — Primora

**Bolsa Futuro Digital | Instituto Federal de Brasília (IFB)**

## Sobre o projeto

O Projeto Primora tem como objetivo desenvolver uma solução para tratamento, padronização, validação, armazenamento e disponibilização de dados cadastrais de clientes e vendedores.

O projeto contempla rotinas de processamento de dados com Python e Pandas, além da integração prevista com PostgreSQL e uma API desenvolvida em Django.

## Tecnologias

- Python
- Pandas
- Django e Django REST Framework
- PostgreSQL
- API ViaCEP
- Git e GitHub

## Estrutura do projeto

```text
projeto_integrador_02_primora_ifb/
├── dados/
│   └── tratados/
├── documentacao/
├── scripts/
├── README.md
└── requirements.txt
```

A estrutura acima representa os componentes da etapa de tratamento de dados. O projeto também possui desenvolvimento de componentes Django em branch específica, cuja integração ainda será realizada.

## Tratamento dos dados

A base analisada contém **47 clientes e 11 campos cadastrais**.

Foram realizadas rotinas de padronização e conferência de:

- Bairros e regiões administrativas
- Telefones fixos e celulares
- Datas de cadastro
- Formatação dos CNPJs
- Identificadores de clientes
- Razões sociais
- Endereços de e-mail
- CEPs e informações de localização
- Cidades e unidades federativas
- Vendedores responsáveis

## Resultados das auditorias

| Verificação | Resultado |
|---|---:|
| Clientes analisados | 47 |
| Campos cadastrais revisados | 11 |
| Alterações de bairros | 33 |
| Alterações de telefones | 25 |
| Alterações de datas | 24 |
| Alterações de formatação de CNPJs | 9 |
| Total de transformações auditadas | 91 |
| Ocorrências na auditoria de e-mails | 14 |

Os dados originais foram preservados. As transformações e inconsistências identificadas estão registradas em arquivos de auditoria.

## Validações e limitações

A validação matemática identificou 47 CNPJs com dígitos verificadores inválidos, embora todos estejam no formato estabelecido.

A auditoria de e-mails identificou quatro clientes compartilhando um endereço e dez endereços contendo caracteres não ASCII.

As consultas de CEP permitiram identificar diferenças de nomenclatura, possíveis conflitos de localização e registros sem confirmação.

**As verificações não representam confirmação cadastral em bases oficiais.** Informações não confirmadas foram preservadas, sem substituição por dados presumidos.

## Arquivos de saída

Os resultados do processamento estão organizados em `dados/tratados/`, incluindo:

- `clientes_tratados.csv`
- `auditoria_tratamento.csv`
- `auditoria_emails.csv`
- `auditoria_enderecos.csv`
- `validacao_ceps.csv`

## Documentação técnica

A pasta `documentacao/` reúne os registros de diagnóstico, tratamento e validação, incluindo:

- `tratamento_bairros.md`
- `tratamento_telefones.md`
- `tratamento_datas.md`
- `tratamento_cnpjs.md`
- `validacao_emails.md`
- `validacao_ceps.md`
- `validacao_campos_cadastrais.md`

## API e integração

O projeto prevê a disponibilização dos dados por meio de uma API REST em Django, com persistência em PostgreSQL.

O desenvolvimento dos componentes da aplicação ocorre em paralelo ao tratamento de dados. A integração, os testes e a validação conjunta ainda fazem parte das próximas etapas.

## Próximas etapas

- Integrar os componentes de tratamento de dados e Django.
- Configurar e validar a persistência em PostgreSQL.
- Implementar ou concluir os endpoints necessários.
- Executar testes de integração.
- Consolidar a documentação.
- Preparar a apresentação final.

## Equipe

**Neidiman Raposo Lima e Sarah Vilanova**

Projeto desenvolvido no programa Bolsa Futuro Digital, do Instituto Federal de Brasília (IFB).
