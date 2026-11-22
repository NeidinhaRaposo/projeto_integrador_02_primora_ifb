# 🔎 Revisão técnica da API — 14/11/2026

## 1. Identificação

- **Projeto:** Primora — Projeto Integrador IFB
- **Responsável pela revisão:** Neidiman Raposo Lima
- **Branch analisada:** `desenvolvimento_sarah`
- **Branch utilizada para documentação:** `desenvolvimento_neidiman`
- **Data:** 14/11/2026
- **Objetivo:** verificar a implementação da API Django REST Framework desenvolvida por Sarah, identificar problemas e validar seu funcionamento com PostgreSQL.

## 2. Arquivos analisados

- `vendas/models.py`
- `vendas/serializers.py`
- `vendas/views.py`
- `vendas/tests.py`
- `vendas/migrations/0001_initial.py`
- `vendas/migrations/0002_alter_vendedor_options.py`
- `config/urls.py`
- `config/settings.py`
- `requirements.txt`
- `.env.example`

A revisão foi realizada sem modificar os arquivos da branch de Sarah.

## 3. Preparação do ambiente

Foi configurado um ambiente local para executar a API e verificar sua integração com o banco de dados.

**Tecnologias utilizadas:**
- Python 3.12.3
- Django 6.1.3
- Django REST Framework
- PostgreSQL 16
- Ambiente virtual Python (`.venv`)

**Procedimentos realizados:**
1. Instalação das dependências declaradas em `requirements.txt`.
2. Instalação e inicialização do PostgreSQL.
3. Criação de banco e usuário locais para testes.
4. Configuração local das variáveis de ambiente.
5. Aplicação das migrações existentes.
6. Inicialização do servidor de desenvolvimento Django.

Nenhuma credencial ou chave secreta foi registrada nesta documentação.

## 4. Verificações do Django e PostgreSQL

### 4.1 Migrações

Comando utilizado:

`python manage.py showmigrations vendas`

Foram identificadas as migrações:
- `0001_initial`
- `0002_alter_vendedor_options`

Inicialmente, ambas estavam pendentes no banco recém-criado.

Comando utilizado:

`python manage.py migrate`

**Resultado:** todas as migrações foram aplicadas com sucesso, incluindo as migrações da aplicação `vendas`.

### 4.2 Verificação do projeto

Comando utilizado:

`python manage.py check`

**Resultado:**

`System check identified no issues (0 silenced).`

### 4.3 Inicialização do servidor

Comando utilizado:

`python manage.py runserver`

**Resultado:** servidor Django iniciado com sucesso em `127.0.0.1:8000`.

A rota raiz (`/`) retornou HTTP 404 porque não existe uma página inicial configurada. Isso não foi considerado defeito da API.

## 5. Testes funcionais executados

| Verificação | Resultado | Situação |
|---|---|---|
| `GET /api/clientes/` com banco vazio | HTTP 200, lista `[]` | Aprovado |
| `GET /api/vendedores/` com banco vazio | HTTP 200, lista `[]` | Aprovado |
| POST de vendedor sem autenticação | HTTP 401 Unauthorized | Aprovado |
| POST de vendedor com token válido | HTTP 201 Created | Aprovado |
| Criação de cliente diretamente pelo Django ORM | Registro criado no PostgreSQL | Aprovado |
| `GET /api/clientes/` com registro cadastrado | HTTP 200, cliente retornado | Aprovado |
| `GET /api/clientes/1/` | HTTP 200, cliente específico retornado | Aprovado |
| Atualização de cliente por PUT | HTTP 200, nome atualizado | Aprovado |
| Exclusão de cliente pela interface da API | Operação concluída; usuário relatou HTTP 204 | Aprovado conforme relato |
| Tentativa de excluir vendedor com cliente vinculado | HTTP 409 Conflict, conforme confirmação da revisão | Aprovado conforme relato |
| Filtro `?id_cliente=TESTE002` | Cliente correspondente encontrado | Aprovado |
| Filtro `?bairro_normalizado=Centro` com banco vazio | HTTP 200, lista `[]` | Consulta aceita; filtragem efetiva não comprovada |
| `GET /api/schema/` | HTTP 200 | Aprovado |
| `GET /api/docs/` | ReDoc exibido | Rota funciona, mas ferramenta incorreta |
| `GET /api/redoc/` | HTTP 404 | Pendente de correção |
| Login em `/admin/` | Autenticação administrativa realizada | Aprovado |
| Criação de token de autenticação | Token criado e localizado no banco | Aprovado |

### 5.1 Validação de dados

Uma tentativa inicial de cadastrar vendedor com o campo `nome` retornou HTTP 400, informando que `nome_vendedor` era obrigatório.

Após utilizar o nome correto do campo, o cadastro retornou HTTP 201.

**Conclusão:** a rejeição inicial foi causada por dados de teste incorretos, não por defeito identificado no código.

### 5.2 Dados fictícios

Foram utilizados registros fictícios, incluindo:
- Vendedor Teste;
- Cliente Teste Primora;
- Cliente Teste Atualizado;
- Cliente Protegido.

Esses registros foram utilizados exclusivamente no banco PostgreSQL local para validar as operações.

## 6. Pendências confirmadas para Sarah

### 6.1 Corrigir as rotas da documentação OpenAPI

**Arquivo:** `config/urls.py`

**Problema identificado:**
- `/api/docs/` apresenta ReDoc, embora deva apresentar Swagger UI.
- `/api/redoc/` não está configurado e retorna HTTP 404.
- `/api/schema/` funciona corretamente.

**Correção necessária:**
1. Importar `SpectacularSwaggerView` de `drf_spectacular.views`.
2. Manter `SpectacularRedocView` para a documentação ReDoc.
3. Configurar `/api/docs/` com `SpectacularSwaggerView.as_view(url_name='schema')`.
4. Configurar `/api/redoc/` com `SpectacularRedocView.as_view(url_name='schema')`.
5. Manter `/api/schema/` com `SpectacularAPIView`.
6. Reiniciar o servidor e verificar as três páginas.

**Resultado esperado:**

| Endereço | Ferramenta |
|---|---|
| `/api/schema/` | Esquema OpenAPI |
| `/api/docs/` | Swagger UI |
| `/api/redoc/` | ReDoc |

### 6.2 Implementar testes automatizados

**Arquivo:** `vendas/tests.py`

**Problema identificado:** o arquivo contém apenas a estrutura inicial padrão, sem testes automatizados implementados.

**Correção necessária:**
1. Criar testes para listagem e consulta individual de clientes e vendedores.
2. Testar criação de registros válidos.
3. Testar rejeição de dados obrigatórios ausentes.
4. Testar autenticação e bloqueio de escrita sem credenciais.
5. Testar atualização e exclusão de registros.
6. Testar os filtros disponíveis com dados cadastrados.
7. Testar a proteção contra exclusão de vendedores vinculados a clientes.
8. Executar `python manage.py test` e corrigir eventuais falhas.

## 7. Pontos que exigem confirmação adicional

- Verificar todos os filtros com registros representativos, incluindo bairro, vendedor e CNPJ.
- Verificar se os campos definidos nos modelos contemplam integralmente os requisitos do projeto.
- Confirmar se existe exigência de cadastrar clientes e vendedores no Django Admin. Os modelos não apareceram no painel administrativo durante a revisão.
- Realizar testes automatizados de regressão após as correções.

Esses pontos não foram classificados como defeitos confirmados.

## 8. Conclusão

A revisão constatou que a API executa corretamente as principais operações funcionais testadas, incluindo integração com PostgreSQL, autenticação, consultas, criação e atualização de registros.

Foram identificadas duas pendências confirmadas:
1. Ajuste das rotas de documentação Swagger UI e ReDoc.
2. Implementação de testes automatizados.

A revisão foi realizada sem alterar o código desenvolvido por Sarah. As correções identificadas deverão ser implementadas pela própria desenvolvedora.

**Registro técnico:** Neidiman Raposo Lima — 14/11/2026.

## Revisão complementar da API — 21/11/2026

### Alterações examinadas

Foram analisadas as atualizações recentes da branch `desenvolvimento_sarah`:

- Implementação da documentação Swagger.
- Inclusão de testes automatizados da API em `vendas/tests.py`.
- Criação do modelo `Auditoria` em `vendas/models.py`.
- Registro do modelo `Auditoria` no Django Admin.
- Remoção do registro duplicado de Token no Admin.

### Verificação do modelo Auditoria

O modelo apresenta os campos `id`, `id_cliente`, `campo_alterado`, `valor_original`, `valor_tratado` e `motivo_alteracao`.

A estrutura foi conferida, mas ainda não foi validada a importação dos registros de auditoria produzidos pelo ETL.

### Pendência identificada

A pasta `vendas/migrations` contém migrações até `0004_ativar_unaccent.py`.

Foi executado:

`python manage.py makemigrations --check --dry-run`

O Django identificou a migração pendente `0005_auditoria.py`, responsável pela criação do modelo `Auditoria`.

A pendência foi encaminhada à responsável pela API.

### Ambiente de desenvolvimento

Após a atualização do Linux para uma versão com Python 3.14, o ambiente virtual anterior apresentou incompatibilidades.

Foi instalado o pacote `python3.14-venv`, recriado o ambiente virtual e reinstaladas com sucesso as dependências de `requirements.txt`.

O ambiente anterior foi preservado em `.venv_antigo`.

### Observações

- A execução dos testes automatizados da API ainda não foi validada nesta revisão.
- A verificação de migrações apresentou também falha de autenticação do usuário `primora_user` no PostgreSQL.
- Nenhuma migração foi criada ou aplicada.
- Nenhum arquivo do código da Sarah foi alterado.
- Os testes funcionais realizados na revisão anterior não foram repetidos.

### Conclusão

A revisão complementar permitiu verificar as novas implementações da API e identificar a ausência da migração do modelo `Auditoria`, pendência encaminhada à responsável pelo desenvolvimento.

A análise foi realizada sem modificar o código da branch `desenvolvimento_sarah` e sem repetir os testes funcionais da revisão anterior.

**Registro técnico:** Neidiman Raposo Lima – 21/11/2026.

---

### Retificação da revisão de 21/11/2026 — registrada em 22/11/2026

Na revisão complementar de 21/11/2026, foi registrada a suposta ausência da migração `0005_auditoria.py`.

Após nova conferência realizada em 22/11/2026, confirmou-se que a migração já havia sido criada e enviada por Sarah Vilanova.

A conclusão anterior foi causada pela utilização de uma cópia local desatualizada da branch `desenvolvimento_sarah`, e não por uma falha ou omissão da desenvolvedora.

A migração `0005_auditoria.py` foi identificada e aplicada com sucesso em 22/11/2026.

**Conclusão:** a pendência atribuída à desenvolvedora na revisão anterior foi considerada improcedente e está formalmente retificada neste registro.

**Registro técnico:** Neidiman Raposo Lima — 22/11/2026.

---

## Revisão técnica final da API — 22/11/2026

### 1. Migrações do Django

Foram identificadas e aplicadas com sucesso as seguintes migrações:

- `0003_alter_cliente_cep_normalizado_and_more`
- `0004_ativar_unaccent`
- `0005_auditoria`

A migração `0005_auditoria.py` já estava presente no trabalho desenvolvido por Sarah Vilanova.

### 2. Testes automatizados

**Comando executado:**

`python manage.py test vendas`

**Resultados:**

- Testes encontrados: 40
- Testes executados: 40
- Testes aprovados: 40
- Falhas: 0
- Erros: 0
- Tempo de execução: 51,032 segundos
- Resultado final: `OK`

Os testes utilizaram um banco temporário criado pelo Django, removido automaticamente após a execução.

### 3. Documentação da API

| Recurso | Endereço | Resultado |
|---|---|---|
| Swagger UI | `/api/docs/` | Funcionando |
| ReDoc | `/api/redoc/` | Funcionando |
| Schema OpenAPI | `/api/schema/` | Funcionando — OpenAPI 3.0.3 |

A documentação apresenta operações de autenticação, consultas e CRUD de clientes e vendedores.

### 4. Verificação dos endpoints

| Endpoint | Resultado |
|---|---|
| `/api/clientes/` | HTTP 200 OK |
| `/api/vendedores/` | HTTP 200 OK |

A consulta de clientes retornou registros em formato JSON, incluindo o cliente de teste `TESTE002` — Cliente Protegido.

A consulta de vendedores retornou registros em formato JSON, incluindo o ID 1 — Vendedor Teste.

### 5. Integração com PostgreSQL

Foi realizada uma consulta à tabela `vendas_cliente`.

**Resultado:** 48 registros.

A quantidade é consistente com os 47 clientes tratados pelo ETL de Neidiman e um cliente adicional utilizado nos testes.

A API conseguiu consultar os registros armazenados no PostgreSQL.

A conferência individual dos 47 clientes não foi realizada nesta sessão.

### 6. Conclusão

As verificações realizadas em 22/11/2026 confirmaram o funcionamento das migrações, dos 40 testes automatizados, da documentação OpenAPI, dos endpoints consultados e da integração com PostgreSQL.

As pendências anteriormente registradas sobre Swagger, ReDoc, testes automatizados e migração da auditoria foram solucionadas ou esclarecidas.

A revisão não identificou falhas nas funcionalidades verificadas.

A conclusão desta revisão não substitui a conferência final dos demais requisitos do Projeto Integrador Primora.

**Registro técnico:** Neidiman Raposo Lima — 22/11/2026.