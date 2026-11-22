# 🌷 Projeto — API de Consumo de Dados da Distribuidora Vetor

<div align="center">

**🌐 Django REST Framework · 🐘 PostgreSQL · 🔐 Autenticação por token**

**Projeto Integrador 02 | Bolsa Futuro Digital — IFB**

</div>

Documentação técnica da **API Django REST Framework** do Projeto Integrador **Primora**, desenvolvida para consulta e gerenciamento dos dados cadastrais da **Distribuidora Vetor**.

## 📑 Índice
1. [Descrição do sistema](#1-descrição-do-sistema)
2. [Criação de ambiente](#2-criação-de-ambiente)
3. [Instalação de pacotes](#3-instalação-de-pacotes)
4. [Instruções de instalação](#4-instruções-de-instalação)
5. [Como rodar o servidor](#5-como-rodar-o-servidor)

---

## 🌟 1. Descrição do sistema

A API dá acesso, por requisições HTTP, aos dados de **clientes** e **vendedores** da Distribuidora Vetor depois do tratamento feito pelo ETL.

### ✨ Funcionalidades
- Gerenciamento de clientes e vendedores: operações de consulta, cadastro, atualização e exclusão (CRUD).
- Consulta de clientes por vendedor: filtragem de clientes vinculados a determinado vendedor.
- Consulta de clientes por bairro: busca parcial pelo nome do bairro, sem distinção entre maiúsculas e minúsculas e ignorando acentos.
- Controle de acesso: permite consultas públicas (GET) sem autenticação e restringe operações CRUD a usuários autenticados.
- Documentação da API: disponibilizada em Swagger e Redoc.
- Painel administrativo: gerenciamento das tabelas do sistema, incluindo a tabela de Auditoria do ETL, acessível exclusivamente pelo Django Admin e não exposta pela API.

### 📁 Estrutura de pastas
```text
config/            configurações do projeto (settings.py, urls.py)
vendas/
  models.py        tabelas: Vendedor, Cliente e Auditoria
  serializers.py   conversão dos dados para JSON
  views.py         regras da API, filtros e rotas de busca
  admin.py         tabelas registradas no painel administrativo
  tests.py         40 testes automatizados
  migrations/      scripts que criam as tabelas no banco
.env.example       modelo do arquivo de configuração (sem dados reais)
requirements.txt   lista de pacotes
```

### 🗃️ Modelos de dados

#### 👤 Vendedor

| Campo | Tipo | Obrigatório |
|---|---|---|
| `id_vendedor` | número automático, **chave primária** | gerado pelo banco |
| `nome_vendedor` | texto, até 100 caracteres | sim |

#### 🧾 Cliente

| Campo | Tipo | Obrigatório |
|---|---|---|
| `id` | número automático, **chave primária** | gerado pelo banco |
| `id_cliente` | texto, até 20 caracteres, **único** (ex.: `CLI0001`) | sim |
| `razao_social` | texto, até 200 caracteres | sim |
| `cnpj_normalizado` | texto, até 18 caracteres, com máscara (`00.000.000/0000-00`) | sim |
| `telefone_normalizado` | texto, até 20 caracteres (`(61) 91234-5678`) | não |
| `email` | e-mail | não |
| `bairro_normalizado` | texto, até 100 caracteres | não |
| `cep_normalizado` | texto, até 9 caracteres, com hífen (`70000-000`) | não |
| `data_cadastro_normalizado` | data (`AAAA-MM-DD`) | sim |
| `vendedor` | **chave estrangeira**, indica o vendedor do cliente | sim |

#### 📝 Auditoria (somente no painel administrativo)

| Campo | Descrição |
|---|---|
| `id` | número automático (chave primária) |
| `id_cliente` | código do cliente (texto, sem chave estrangeira) |
| `campo_alterado` | campo tratado pelo ETL (bairro, telefone, data de cadastro, CNPJ) |
| `valor_original` | valor antes do tratamento |
| `valor_tratado` | valor depois do tratamento |
| `motivo_alteracao` | critério usado na alteração |

### 📌 Regras importantes
- O `id` é o número técnico usado nas URLs (`/api/clientes/5/`). O `id_cliente` é o código de negócio e não pode se repetir.
- O CNPJ só tem o **tamanho** conferido. Os dígitos verificadores não são validados.
- Um vendedor que tem clientes **não pode ser excluído**: a API responde com o status HTTP 409 Conflict e uma mensagem explicando o motivo.

---

## 🧰 2. Criação de ambiente

### 🖥️ Requisitos

| Programa | Versão | Função |
|---|---|---|
| Python | 3.13 | Linguagem do projeto |
| PostgreSQL | 18 | Banco de dados |
| Git | qualquer versão atual | Baixar o projeto |

> Observação: Use o **Python 3.13**. Em versões mais novas, um dos pacotes (PyYAML) pode não instalar.

**Passo 1. Baixar o projeto:**
```bash
git clone https://github.com/NeidinhaRaposo/projeto_integrador_02_primora_ifb.git
cd projeto_integrador_02_primora_ifb
```

**Passo 2. Criar o ambiente virtual:**

Windows (PowerShell):
```powershell
python -m venv venv
```
Linux/macOS:
```powershell
python3 -m venv venv
```

**Passo 3. Ativar o ambiente virtual:**

Windows (PowerShell):
```powershell
venv\Scripts\activate
```
Linux/macOS:
```powershell
source venv/bin/activate
```

---

## 📦 3. Instalação de pacotes

Com o ambiente virtual ativo, instale todos os pacotes de uma vez:
```bash
pip install -r requirements.txt
```

Pacotes principais da API:

| Pacote | Versão | Função |
|---|---|---|
| Django | 6.1.3 | Framework do projeto: tabelas (models), migrações e painel administrativo |
| djangorestframework | 3.18.3 | Cria a API: serializers, rotas e autenticação por token |
| django-filter | 26.2 | Filtros pela URL (`?campo=valor`) |
| drf-spectacular | 0.30.0 | Gera a documentação Swagger e Redoc |
| python-dotenv | 1.2.4 | Lê as configurações secretas do arquivo `.env` |
| psycopg2-binary | 2.9.13 | Conecta o Django ao PostgreSQL |

O `requirements.txt` também traz os pacotes usados pelo ETL (Pandas e outros) e as dependências dos pacotes acima.

### 🔎 Conferir a instalação
```bash
pip list
```
Os pacotes da tabela devem aparecer na lista, com as versões indicadas.

---

## ⚙️ 4. Instruções de instalação

Faça os passos na ordem, com o ambiente virtual ativo e na pasta do projeto.

**Passo 1. Criar o banco de dados:**

No PostgreSQL (pgAdmin ou `psql`), crie um banco **vazio** e o nomeie (ex.: `distribuidora_vetor`).

**Passo 2. Criar o arquivo `.env`:**

Copie o modelo:

- Windows: `copy .env.example .env`
- Linux/macOS: `cp .env.example .env`

Abra o `.env` e preencha:

| Campo | O que informar |
|---|---|
| `DJANGO_SECRET_KEY` | chave secreta (veja abaixo como gerar) |
| `DB_NAME` | nome do banco criado no passo 1 (ex.: `distribuidora_vetor`) |
| `DB_USER` | usuário do PostgreSQL |
| `DB_PASSWORD` | senha do usuário |
| `DB_HOST` | `localhost` |
| `DB_PORT` | `5432` |

Para gerar a chave secreta aleatória:
```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```
Copie o resultado para `DJANGO_SECRET_KEY`.

> Observação: O `.env` tem dados sensíveis. Ele está no `.gitignore` e **nunca deve ser enviado ao GitHub**. Apenas o `.env.example`, com valores de exemplo, é versionado.

**Passo 3. Criar as tabelas:**
```bash
python manage.py migrate
```
Cria as tabelas `vendas_vendedor`, `vendas_cliente` e `vendas_auditoria`, mais as tabelas internas do Django. Uma das migrações ativa a extensão `unaccent` do PostgreSQL, usada na busca por bairro sem acentos.

> Observação: Se aparecer erro de permissão ao ativar a extensão, um superusuário do PostgreSQL deve rodar `CREATE EXTENSION unaccent;` no banco. Após isso, repetir o `migrate`.

**Passo 4. Criar o usuário administrador:**
```bash
python manage.py createsuperuser
```
Crie um usuário e uma senha para acessar o painel administrativo (/admin/) e autenticar as requisições à API por meio de token.

**Passo 5. Carregar os dados do ETL:**

Após a criação das tabelas (Passo 3), executar a carga dos dados na seguinte ordem:
1. `vendas_vendedor`;
2. `vendas_cliente`;
3. `vendas_auditoria`;

> Observação: os arquivos CSV usam `;` como separador e codificação UTF-8.

> 📚 **Documentação complementar:** os procedimentos de tratamento e integração dos dados estão registrados em [Integração PostgreSQL](integracao_postgresql.md) e [Relatório técnico do ETL](relatorio_tecnico_etl.md). Este README descreve a ordem de carga, mas não fornece um comando de importação específico.

---

## 🚀 5. Como rodar o servidor

Com o ambiente virtual ativo e na pasta do projeto:

**Passo 1. Iniciar:**
```bash
python manage.py runserver
```
Deve aparecer `Starting development server at http://127.0.0.1:8000/`. Para parar, pressione `Ctrl + C`.

**Passo 2. Acessar:**

| Endereço | O que é |
|---|---|
| `http://127.0.0.1:8000/api/` | Lista das rotas da API |
| `http://127.0.0.1:8000/api/docs/` | Documentação interativa (Swagger) |
| `http://127.0.0.1:8000/api/redoc/` | Documentação em Redoc |
| `http://127.0.0.1:8000/api/schema/` | Arquivo do schema OpenAPI |
| `http://127.0.0.1:8000/admin/` | Painel administrativo (use o usuário do passo 4 da instalação) |

### 🛣️ Rotas da API

| Método | Rota | Descrição |
|---|---|---|
| GET, POST | `/api/clientes/` | Lista e cadastra clientes |
| GET, PUT, PATCH, DELETE | `/api/clientes/{id}/` | Detalha, altera e exclui um cliente |
| GET | `/api/clientes/bairro/{nome}/` | Clientes de um bairro |
| GET | `/api/clientes/vendedor/{id}/` | Clientes de um vendedor |
| GET, POST | `/api/vendedores/` | Lista e cadastra vendedores |
| GET, PUT, PATCH, DELETE | `/api/vendedores/{id}/` | Detalha, altera e exclui um vendedor |
| GET | `/api/vendedores/{id}/clientes/` | Clientes de um vendedor específico |
| POST | `/api/auth/token/` | Login: devolve o token de acesso |

> Observação: Nas rotas com `{id}`, use o `id` numérico (e não o `id_cliente`).

### 📍 Busca por bairro

> Observação: A rota `/api/clientes/bairro/{nome}/` realiza busca parcial pelo nome do bairro, sem distinção entre letras maiúsculas e minúsculas e ignorando acentos. A busca não contempla abreviações.

*Exemplo 1*: A consulta por `aguas claras` retorna registros correspondentes a `Águas Claras`, `Aguas Claras - DF` e `Sul (Águas Claras)`.

*Exemplo 2*: A consulta por `Vicente` não retorna registros com a abreviação `Vte Pires`. Já a consulta por `Pires` retorna os registros correspondentes.

### 🔍 Filtros por parâmetros de consulta (valores exatos)

A rota /api/clientes/ permite filtrar os registros pelos seguintes parâmetros:

```text
/api/clientes/?id_cliente=CLI0002
/api/clientes/?vendedor=3
/api/clientes/?bairro_normalizado=Taguatinga
/api/clientes/?cnpj_normalizado=11.111.111/1111-11
```
> Observação: Os filtros podem ser utilizados individualmente ou combinados na mesma requisição, utilizando `&` entre os parâmetros.

### 🔐 Login e permissões

| Situação | Permissões |
|---|---|
| Sem login | Apenas consultar (GET) |
| Com token | Consultar, cadastrar, alterar e excluir |

> Observação: Requisições de cadastro, alteração ou exclusão sem autenticação retornam erro HTTP 401 (Unauthorized).

*Como obter e usar o token (PowerShell):*
```powershell
# 1. Obter o token (use o usuário e a senha criados no passo 4 da instalação)
$resposta = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8000/api/auth/token/ `
  -Body @{ username = 'SEU_USUARIO'; password = 'SUA_SENHA' }

# 2. Usar o token para cadastrar um vendedor
$cabecalho = @{ Authorization = "Token $($resposta.token)" }
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8000/api/vendedores/ `
  -Headers $cabecalho -ContentType 'application/json' `
  -Body '{"nome_vendedor": "Novo Vendedor"}'
```bash
Na documentação interativa (`/api/docs/`), clique em **Authorize** e informe `Token <seu-token>`.

### 🛠️ Painel administrativo

O painel administrativo, acessível em `/admin/`, permite gerenciar as tabelas **Vendedores**, **Clientes** e **Auditorias**, além de **Usuários**, **Grupos** e **Tokens**.

- **Clientes**: pesquisa por ID, razão social e CNPJ; filtros por bairro e vendedor.
- **Auditorias**: pesquisa por cliente, campo alterado e motivo da alteração; filtro por tipo de alteração.

### 🧪 Testes automatizados

Para executar os testes, utilize o comando:
```
python manage.py test
```bash
**Resultado verificado em 22/11/2026:** 40 testes automatizados da API aprovados (`Ran 40 tests` e `OK`).

O Django cria automaticamente um banco de dados temporário (`test_<nome_do_banco>`) para executar os testes e o remove ao final, sem modificar os dados do banco principal. Para isso, o usuário do PostgreSQL precisa ter permissão para criar bancos de dados.

---

<div align="center">

**🌷 Primora | API REST · Organização, qualidade e acesso aos dados**

</div>
