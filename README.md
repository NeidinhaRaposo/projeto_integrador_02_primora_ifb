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

As duas frentes de desenvolvimento foram integradas ao PostgreSQL. Em 22/11/2026, foram confirmados o funcionamento dos endpoints de clientes e vendedores (HTTP 200 OK) e a aprovação dos 40 testes automatizados da API Django. Em 24/11/2026, a carga integrada das cinco tabelas foi executada e os 66 testes existentes foram aprovados.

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
│       ├── auditoria_cnpjs.csv
│       ├── auditoria_inconsistencias.csv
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
├── config/
├── vendas/
├── manage.py
├── .env.example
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
| 📍 Endereços | 44 ocorrências registradas no banco |
| 🏘️ Bairro ausente | 1 ocorrência |
| **Total de ocorrências no banco** | **106** |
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
| `auditoria_cnpjs.csv` | Inconsistências de CNPJ |
| `auditoria_inconsistencias.csv` | Inconsistências adicionais |

---

## 🐘 Integração com PostgreSQL

A integração dos dados tratados com o PostgreSQL foi implementada e validada.

### ✅ Resultados — 24/11/2026

| Tabela | Registros |
|---|---:|
| `vendas_vendedor` | 5 |
| `vendas_clienteoriginal` | 47 |
| `vendas_cliente` | 47 |
| `vendas_auditoria` | 91 |
| `vendas_inconsistencia` | 106 |

A carga utiliza o ORM do Django e uma transação atômica. Os registros existentes são preservados por `get_or_create`. Os dados originais são armazenados em JSON; as transformações e inconsistências são registradas separadamente. Divergências de endereço não são corrigidas automaticamente. O registro de teste `TESTE002` e seu vendedor de teste foram removidos da base local.

---

## 🗃️ Modelagem do banco de dados

### MER — Modelo Entidade-Relacionamento

```mermaid
flowchart LR
    V["VENDEDOR"] ---|"1"| R{"ATENDE"}
    R ---|"0..N"| C["CLIENTE"]
    A["AUDITORIA"]
    O["CLIENTE ORIGINAL"]
    I["INCONSISTÊNCIA"]
```

Um vendedor pode atender zero ou vários clientes. Cada cliente está associado a exatamente um vendedor. Auditoria, ClienteOriginal e Inconsistencia utilizam o código textual `id_cliente` para identificação lógica, sem chave estrangeira.

### DER — Diagrama Entidade-Relacionamento

```mermaid
erDiagram
    VENDAS_VENDEDOR ||--o{ VENDAS_CLIENTE : atende
    VENDAS_VENDEDOR {
        int id_vendedor PK
        varchar nome_vendedor
    }
    VENDAS_CLIENTE {
        int id PK
        varchar id_cliente UK
        varchar razao_social
        varchar cnpj_normalizado
        varchar telefone_normalizado
        varchar email
        varchar bairro_normalizado
        varchar cep_normalizado
        date data_cadastro_normalizado
        int vendedor_id FK
    }
    VENDAS_AUDITORIA {
        int id PK
        varchar id_cliente
        varchar campo_alterado
        text valor_original
        text valor_tratado
        text motivo_alteracao
        timestamptz data_registro
    }
    VENDAS_CLIENTEORIGINAL {
        integer id PK
        varchar id_cliente UK
        jsonb dados_originais
        timestamptz data_importacao
    }
    VENDAS_INCONSISTENCIA {
        integer id PK
        varchar id_cliente
        varchar campo
        text valor_original
        text valor_tratado
        text tipo_inconsistencia
        timestamptz data_registro
    }
```

PK: chave primária; FK: chave estrangeira; UK: restrição de unicidade. Os identificadores automáticos das duas novas tabelas são representados genericamente como inteiros.

[Documentação completa da modelagem](documentacao/modelagem_banco.md)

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

> **📌 Observação:** os 26 testes automatizados do ETL e os 40 testes automatizados da API Django foram executados e aprovados separadamente. A carga integrada foi executada em 24/11/2026; a instalação em ambiente novo ainda não foi validada.

---

## ⚙️ Instalação e configuração do projeto

### 1. Requisitos e criação do ambiente

Ambiente local validado em 24/11/2026: Python 3.14.4 e PostgreSQL 16.15. Instale Python, PostgreSQL e Git. O repositório é privado: o usuário precisa de acesso autorizado para cloná-lo.

```bash
git clone https://github.com/NeidinhaRaposo/projeto_integrador_02_primora_ifb.git
cd projeto_integrador_02_primora_ifb
```

Linux/macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows (PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 2. Instalação dos pacotes

Com o ambiente virtual ativo:

```bash
python -m pip install -r requirements.txt
```

### 3. Configuração do PostgreSQL

Com o serviço PostgreSQL iniciado, acesse o pgAdmin ou psql como administrador e execute, substituindo a senha de exemplo por uma senha própria:

```sql
CREATE ROLE primora_user WITH LOGIN PASSWORD 'substitua-por-sua-senha';
CREATE DATABASE primora_db OWNER primora_user;
```

Conecte-se ao banco `primora_db` como administrador e habilite a extensão utilizada na busca sem acentos:

```sql
CREATE EXTENSION IF NOT EXISTS unaccent;
```

Copie `.env.example` para `.env` (`cp .env.example .env` no Linux/macOS ou `Copy-Item .env.example .env` no PowerShell). Gere uma chave secreta:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Preencha o `.env` com os valores locais:

```dotenv
DJANGO_SECRET_KEY='chave-gerada'
DB_NAME='primora_db'
DB_USER='primora_user'
DB_PASSWORD='sua-senha'
DB_HOST='localhost'
DB_PORT='5432'
```

Nunca versione o `.env` com credenciais reais.

### 4. Migrações e carga dos dados

```bash
python manage.py migrate
python scripts/integracao_postgresql.py
python manage.py createsuperuser
```

A carga utiliza os CSVs originais e tratados do projeto. Caso seja necessário regenerar os arquivos tratados, execute antes as rotinas da seção seguinte. A consulta ViaCEP requer internet.

### 5. Como rodar o servidor

```bash
python manage.py runserver
```

- Administração: `http://127.0.0.1:8000/admin/`

- Swagger: `http://127.0.0.1:8000/api/docs/`

- ReDoc: `http://127.0.0.1:8000/api/redoc/`

- OpenAPI: `http://127.0.0.1:8000/api/schema/`

Para interromper o servidor, pressione Ctrl+C. Consulte a [documentação da API](documentacao/README_api.md) para endpoints e autenticação.

### 6. Executar os testes

```bash
python -m unittest discover -s testes -v
python manage.py test
```

Para os testes Django, o usuário do PostgreSQL precisa de permissão para criar o banco temporário de testes. Em ambiente local de desenvolvimento, o administrador pode concedê-la com `ALTER ROLE primora_user CREATEDB;`.

A instalação completa em outro computador ainda não foi validada.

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

Após gerar os CSVs, execute `python scripts/integracao_postgresql.py` com o banco configurado e as migrações aplicadas.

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

- [x] Carga integrada das cinco tabelas e reexecução dos 66 testes existentes.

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
