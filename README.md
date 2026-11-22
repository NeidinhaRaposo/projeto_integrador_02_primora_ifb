# 🌷 Projeto Integrador 02 — Primora

<div align="center">

### 📊 Tratamento, Validação e Organização de Dados Cadastrais

**Bolsa Futuro Digital | Instituto Federal de Brasília (IFB)**

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)
![Django](https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white)

**🚀 Repositório oficial do Projeto Integrador Primora**

</div>

---

## 🌟 Sobre o projeto

O **Projeto Integrador Primora** tem como objetivo desenvolver uma solução para **tratamento, padronização, validação, armazenamento e disponibilização de dados cadastrais** de clientes e vendedores.

A solução contempla duas frentes de desenvolvimento:

- 🐍 **Tratamento de dados:** processamento, padronização, validação, auditoria e integração com PostgreSQL utilizando Python e Pandas.
- 🌐 **API REST:** desenvolvimento de uma aplicação utilizando Django REST Framework, com persistência em PostgreSQL.

As duas frentes de desenvolvimento foram integradas ao PostgreSQL. Em 22/11/2026, foram confirmados o funcionamento dos endpoints de clientes e vendedores (HTTP 200 OK) e a aprovação dos 40 testes automatizados da API Django. A conferência final dos requisitos e da integração completa permanece em andamento.

A implementação do processo ETL, incluindo a carga dos dados tratados no PostgreSQL, foi concluída e documentada.

---

## 🛠️ Tecnologias utilizadas

| Tecnologia | Finalidade |
|---|---|
| 🐍 **Python** | Desenvolvimento das rotinas de processamento e validação |
| 🐼 **Pandas** | Leitura, análise e tratamento dos dados |
| 🐘 **PostgreSQL** | Armazenamento dos dados tratados e persistência da aplicação |
| 🌐 **Django** | Desenvolvimento da aplicação web |
| 🔗 **Django REST Framework** | Construção da API REST |
| 📍 **ViaCEP** | Consulta e conferência de endereços |
| 🧪 **unittest** | Execução dos testes automatizados |
| 🔧 **Git e GitHub** | Controle de versões e colaboração |

---

## 📁 Estrutura do projeto

A estrutura apresentada a seguir destaca os arquivos e diretórios utilizados no processo ETL. A aplicação Django integra o projeto e possui documentação técnica específica.

```text
📦 projeto_integrador_02_primora_ifb
│
├── 📂 dados
│   ├── 02-clientes_distribuidora_vetor.csv
│   └── 📂 tratados
│       ├── clientes_tratados.csv
│       ├── auditoria_tratamento.csv
│       ├── auditoria_emails.csv
│       ├── auditoria_enderecos.csv
│       └── validacao_ceps.csv
│
├── 📂 scripts
│   ├── analise_inicial.py
│   ├── tratamento_dados.py
│   ├── validar_cnpjs.py
│   ├── consulta_cep.py
│   ├── comparar_enderecos.py
│   └── integracao_postgresql.py
│
├── 📂 testes
│   ├── test_bairros.py
│   ├── test_telefones.py
│   ├── test_datas.py
│   ├── test_cnpjs.py
│   └── test_ceps.py
│
├── 📂 documentacao
│   └── Documentos técnicos de análise, tratamento,
│       validação, modelagem, integração e testes
│
├── README.md
└── requirements.txt
```

> **📌 Observação:** a estrutura acima destaca os componentes do ETL na branch `desenvolvimento_neidiman`. A API Django foi desenvolvida por Sarah Vilanova na branch `desenvolvimento_sarah`, e sua integração com PostgreSQL foi validada em 22/11/2026. A consolidação final das duas frentes permanece em andamento.

---

## 📊 Processamento dos dados

A base original contém **47 clientes e 11 campos cadastrais**.

| Área | Atividade |
|---|---|
| 🏘️ **Bairros** | Padronização de nomes e regiões administrativas |
| 📱 **Telefones** | Padronização de formatos |
| 📅 **Datas** | Padronização das datas de cadastro |
| 🪪 **CNPJs** | Formatação e validação dos dígitos verificadores |
| 🆔 **Identificadores** | Conferência dos códigos de clientes |
| 🏢 **Razões sociais** | Verificação das informações cadastradas |
| 📧 **E-mails** | Identificação de inconsistências |
| 📍 **CEPs** | Consulta e análise de endereços |
| 🏙️ **Cidades e UFs** | Verificação das informações de localização |
| 👥 **Vendedores** | Conferência dos responsáveis cadastrados |

---

## 🔎 Resultados das auditorias

### ✅ Alterações registradas

| Tipo de alteração | Quantidade |
|---|---:|
| 🏘️ Bairros | 33 |
| 📱 Telefones | 25 |
| 📅 Datas | 24 |
| 🪪 Formatação de CNPJs | 9 |
| **📊 Total de alterações** | **91** |

### ⚠️ Inconsistências identificadas

| Verificação | Resultado |
|---|---|
| 🪪 CNPJs | 47 registros com dígitos verificadores inválidos |
| 📧 E-mails | 14 ocorrências registradas na auditoria |
| 🔁 E-mails compartilhados | 4 clientes utilizando um mesmo endereço |
| 🔤 Caracteres não ASCII | 10 endereços de e-mail |
| 📍 Endereços | Auditoria abrangendo os 47 clientes |
| 🗺️ CEPs | Registros ausentes, inválidos, não encontrados e possíveis divergências |

> **🔐 Integridade dos dados:** a base original foi preservada. As inconsistências foram registradas sem substituição automática por informações não confirmadas.

---

## 📂 Arquivos de saída

Os resultados do processamento são armazenados em `dados/tratados/`.

| Arquivo | Finalidade |
|---|---|
| 📄 `clientes_tratados.csv` | Base resultante do tratamento |
| 📝 `auditoria_tratamento.csv` | Registro das transformações realizadas |
| 📧 `auditoria_emails.csv` | Registro de inconsistências nos e-mails |
| 📍 `auditoria_enderecos.csv` | Comparação dos endereços cadastrados com as consultas |
| 🗺️ `validacao_ceps.csv` | Resultados das validações de CEP |

---

## 🐘 Integração com PostgreSQL

A integração dos dados tratados com o PostgreSQL foi implementada e validada.

### ✅ Resultados

- **47 clientes** inseridos na carga inicial.
- Execuções posteriores sem novas inserções duplicadas.
- Modelagem do banco documentada.
- Procedimentos de integração registrados na documentação técnica.
- Preservação dos dados tratados para utilização pelos demais componentes do projeto.

A integração do ETL com PostgreSQL está concluída. Em 22/11/2026, também foi validada a comunicação da API Django com o banco de dados, incluindo consultas aos endpoints de clientes e vendedores com retorno HTTP 200 OK.

Na verificação realizada, a tabela `vendas_cliente` continha 48 registros, quantidade compatível com os 47 clientes da carga inicial do ETL e o registro adicional de teste `TESTE002`. A conferência individual dos 47 registros originais ainda não foi realizada.

---

## 🧪 Testes automatizados

Foram implementados **26 testes automatizados**, organizados em arquivos separados por funcionalidade.

| Funcionalidade | Quantidade |
|---|---:|
| 🏘️ Bairros | 4 |
| 📱 Telefones | 5 |
| 📅 Datas | 7 |
| 🪪 CNPJs | 5 |
| 📍 CEPs | 5 |
| **Total** | **26** |

**Resultado:** todos os testes executados foram aprovados.

Os testes de CEP utilizam respostas simuladas da API ViaCEP, permitindo validar as funcionalidades sem realizar requisições externas durante os testes.

### ▶️ Executar os testes

```bash
python -m unittest discover -s testes -p "test_*.py" -v
```

---

## 📚 Documentação técnica

| Documento | Conteúdo |
|---|---|
| 🔍 [Diagnóstico inicial](documentacao/diagnostico_inicial.md) | Análise inicial da base de dados |
| 🏘️ [Tratamento de bairros](documentacao/tratamento_bairros.md) | Padronização dos bairros |
| 📱 [Tratamento de telefones](documentacao/tratamento_telefones.md) | Padronização dos telefones |
| 📅 [Tratamento de datas](documentacao/tratamento_datas.md) | Padronização das datas |
| 🪪 [Tratamento de CNPJs](documentacao/tratamento_cnpjs.md) | Formatação dos CNPJs |
| 📧 [Validação de e-mails](documentacao/validacao_emails.md) | Análise das inconsistências |
| 📍 [Validação de CEPs](documentacao/validacao_ceps.md) | Consultas e verificações de CEP |
| 🗂️ [Validação de campos cadastrais](documentacao/validacao_campos_cadastrais.md) | Conferência dos demais campos |
| 🧪 [Testes e validação final](documentacao/testes_validacao_final.md) | Registro dos testes e verificações |
| 🧪 [Testes automatizados](documentacao/testes_automatizados.md) | Documentação dos 26 testes automatizados |
| 🐘 [Integração PostgreSQL](documentacao/integracao_postgresql.md) | Implementação e validação da integração |
| 🗃️ [Modelagem do banco](documentacao/modelagem_banco.md) | Estrutura e decisões de modelagem |
| 📊 [Relatório técnico do ETL](documentacao/relatorio_tecnico_etl.md) | Consolidação do desenvolvimento e das decisões técnicas |
| 🌐 [Revisão técnica da API](documentacao/revisao_api_sarah.md) | Validação das migrações, endpoints, documentação interativa e 40 testes automatizados da API Django |
| 🌐 [Documentação da API — Distribuidora Vetor](documentacao/README_api.md) | Instalação, configuração, endpoints, autenticação e testes da API Django REST Framework |

---

## 🌐 API REST e integração

O projeto contempla o desenvolvimento de uma **API REST utilizando Django REST Framework**, com persistência de dados em PostgreSQL.

A aplicação tem como finalidade disponibilizar e gerenciar informações cadastrais de clientes e vendedores.

### 🔄 Etapas de integração

- [x] Desenvolvimento das rotinas de tratamento e auditoria.
- [x] Geração dos arquivos CSV tratados.
- [x] Integração dos dados tratados com PostgreSQL.
- [x] Implementação dos testes automatizados do ETL.
- [x] Documentação técnica do ETL.
- [x] Desenvolvimento inicial da API Django.
- [x] Integração entre a API Django e o PostgreSQL verificada em 22/11/2026.
- [x] Consultas aos endpoints de clientes e vendedores validadas com HTTP 200 OK.
- [x] Execução e aprovação dos 40 testes automatizados da API.
- [ ] Conferência final da integração e dos requisitos do projeto.

> **📌 Observação:** os 26 testes automatizados do ETL e os 40 testes automatizados da API Django foram executados e aprovados separadamente. A conferência final da integração entre os componentes permanece pendente.

---

## ▶️ Execução das rotinas de tratamento

Com o ambiente virtual Python ativado, execute os scripts a partir da raiz do projeto.

**1. Tratamento dos dados**

```bash
python scripts/tratamento_dados.py
```

**2. Validação dos CNPJs**

```bash
python scripts/validar_cnpjs.py
```

**3. Consulta de CEPs**

```bash
python scripts/consulta_cep.py
```

**4. Comparação dos endereços**

```bash
python scripts/comparar_enderecos.py
```

**5. Testes automatizados**

```bash
python -m unittest discover -s testes -p "test_*.py" -v
```

As dependências estão relacionadas no arquivo `requirements.txt`.

A configuração e a execução da integração com PostgreSQL estão descritas na documentação específica.

---

## 🚀 Situação do desenvolvimento

### ✅ Etapa de tratamento de dados — Neidiman

- [x] Análise inicial da base cadastral.
- [x] Tratamento e padronização dos dados.
- [x] Validação de CEPs, CNPJs e demais campos cadastrais.
- [x] Geração dos arquivos de auditoria.
- [x] Integração dos dados tratados com PostgreSQL.
- [x] Modelagem do banco de dados.
- [x] Implementação e execução de 26 testes automatizados.
- [x] Documentação técnica do ETL.
- [x] Relatório técnico do processo ETL.

### 🌐 Etapa de API e integração geral — Equipe

- [x] Desenvolvimento inicial da API Django.
- [x] Validação dos endpoints de clientes e vendedores (HTTP 200 OK).
- [x] Execução e aprovação dos 40 testes automatizados da API Django.
- [x] Verificação da integração da API com PostgreSQL.
- [ ] Conferência final da integração entre ETL e API.
- [ ] Consolidação final da aplicação.
- [ ] Preparação da apresentação final.

---

## 👩‍💻 Equipe

| Integrante | Área de atuação |
|---|---|
| **Neidiman Raposo Lima** | Tratamento, padronização, validação, auditoria de dados e integração ETL/PostgreSQL |
| **Sarah Vilanova** | Desenvolvimento da API Django REST Framework |

---

## 🎓 Instituição

**Instituto Federal de Brasília — IFB**

**Programa Bolsa Futuro Digital**

📌 **Projeto Integrador 02 — Primora**

## 📅 Atualização técnica — 22/11/2026

Nesta etapa, foram realizadas as seguintes verificações:

- ✅ Migrações da aplicação Django aplicadas com sucesso.
- ✅ Endpoints de clientes e vendedores respondendo com HTTP 200 OK.
- ✅ Documentação interativa disponível em Swagger, ReDoc e OpenAPI.
- ✅ 40 testes automatizados da API aprovados.
- ✅ Integração da API com PostgreSQL verificada.
- ✅ Modelagem MER/DER e relatório técnico do ETL atualizados.
- 🔄 Conferência final dos requisitos e consolidação do projeto em andamento.

**Registro técnico:** Neidiman Raposo Lima — 22/11/2026

---

<div align="center">

**🌷 Primora | Organização, qualidade e confiabilidade dos dados**

</div>