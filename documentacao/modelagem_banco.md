# Modelagem do Banco de Dados — Primora

**Data inicial:** 20/11/2026  
**Última atualização:** 24/11/2026  
**Banco:** PostgreSQL — `primora_db`

## 1. Objetivo

Documentar o MER e o DER do Projeto Integrador Primora. A modelagem inicial contemplava Vendedor e Cliente; em 22/11 foi incorporada Auditoria, implementada por Sarah Vilanova. Em 24/11 foram acrescentadas ClienteOriginal e Inconsistencia, além do campo de data de registro da Auditoria.

As tabelas internas do Django não integram este modelo de negócio.

## 2. MER — Modelo Entidade-Relacionamento

### Vendedor

| Atributo | Descrição |
|---|---|
| `id_vendedor` | Identificador primário do vendedor |
| `nome_vendedor` | Nome do vendedor |

### Cliente

| Atributo | Descrição |
|---|---|
| `id` | Identificador primário interno |
| `id_cliente` | Código único do cliente |
| `razao_social` | Razão social |
| `cnpj_normalizado` | CNPJ normalizado |
| `telefone_normalizado` | Telefone tratado |
| `email` | Endereço eletrônico |
| `bairro_normalizado` | Bairro padronizado |
| `cep_normalizado` | CEP normalizado |
| `data_cadastro_normalizado` | Data de cadastro |
| `vendedor_id` | Referência ao vendedor responsável |

### Auditoria

| Atributo | Descrição |
|---|---|
| `id` | Identificador primário |
| `id_cliente` | Código textual do cliente |
| `campo_alterado` | Campo transformado |
| `valor_original` | Valor anterior |
| `valor_tratado` | Valor posterior |
| `motivo_alteracao` | Justificativa da transformação |
| `data_registro` | Data e hora de inserção no banco; pode ser nula |

### ClienteOriginal

| Atributo | Descrição |
|---|---|
| `id` | Identificador primário automático |
| `id_cliente` | Código único do cliente original |
| `dados_originais` | Registro cadastral original em JSON |
| `data_importacao` | Data e hora da importação |

### Inconsistencia

| Atributo | Descrição |
|---|---|
| `id` | Identificador primário automático |
| `id_cliente` | Código textual do cliente |
| `campo` | Campo analisado |
| `valor_original` | Valor de origem |
| `valor_tratado` | Valor tratado ou referência para comparação, quando disponível |
| `tipo_inconsistencia` | Descrição da ocorrência |
| `data_registro` | Data e hora de inserção no banco |

### Relacionamento e cardinalidade

Um vendedor pode atender zero ou vários clientes. Cada cliente deve estar associado a exatamente um vendedor. A exclusão de vendedores vinculados a clientes é protegida pelo modelo Django (`PROTECT`).

Auditoria, ClienteOriginal e Inconsistencia utilizam o código textual `id_cliente` para identificação lógica, sem chave estrangeira. Essa separação permite preservar registros históricos independentemente do cadastro tratado.

```mermaid
flowchart LR
    V["VENDEDOR"] ---|"1"| R{"ATENDE"}
    R ---|"0..N"| C["CLIENTE"]
    A["AUDITORIA"]
    O["CLIENTE ORIGINAL"]
    I["INCONSISTÊNCIA"]
```

## 3. DER — Diagrama Entidade-Relacionamento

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

Os identificadores automáticos das duas novas tabelas são representados genericamente como inteiros; o tamanho físico depende da configuração de `DEFAULT_AUTO_FIELD` do Django.

### 3.1. Chaves e restrições

| Tabela | PK | UNIQUE adicional | FK |
|---|---|---|---|
| `vendas_vendedor` | `id_vendedor` | — | — |
| `vendas_cliente` | `id` | `id_cliente` | `vendedor_id` → `vendas_vendedor.id_vendedor` |
| `vendas_auditoria` | `id` | — | — |
| `vendas_clienteoriginal` | `id` | `id_cliente` | — |
| `vendas_inconsistencia` | `id` | — | — |

Os campos `id_cliente` de Auditoria e Inconsistencia possuem índice, mas não restrição de unicidade, pois um cliente pode ter várias ocorrências.

### 3.2. Campos obrigatórios e opcionais

- Vendedor: identificador e nome obrigatórios.
- Cliente: identificador, código, razão social, CNPJ, data de cadastro e vendedor obrigatórios. Telefone, e-mail, bairro e CEP admitem valores nulos.
- Auditoria: identificador, código, campo e motivo obrigatórios; valores original e tratado e data de registro admitem nulos.
- ClienteOriginal: identificador, código, JSON e data de importação obrigatórios.
- Inconsistencia: identificador, código, campo, tipo e data de registro obrigatórios; valores original e tratado admitem nulos.

## 4. Verificação da estrutura e integração

Em 20/11/2026 foram consultadas diretamente as estruturas de Vendedor e Cliente:

```bash
sudo -u postgres psql -P pager=off -d primora_db -c "\d vendas_cliente"
sudo -u postgres psql -P pager=off -d primora_db -c "\d vendas_vendedor"
```

Em 24/11/2026 foi aplicada a migração `0006_clienteoriginal_inconsistencia_and_more` e executada a integração pelo ORM Django:

```bash
python manage.py migrate
python scripts/integracao_postgresql.py
```

| Tabela | Registros |
|---|---:|
| `vendas_vendedor` | 5 |
| `vendas_cliente` | 47 |
| `vendas_clienteoriginal` | 47 |
| `vendas_auditoria` | 91 |
| `vendas_inconsistencia` | 106 |
| **Total** | **296** |

As 106 ocorrências compreendem 47 CNPJs com dígitos verificadores inválidos, 14 ocorrências de e-mail, 1 bairro ausente e 44 ocorrências de endereço. Divergências de endereço não representam necessariamente erros confirmados. A referência retornada pela consulta de CEP não constitui correção automática do cadastro.

O aviso de incompatibilidade de collation (2.39 e 2.43) permanece no ambiente local, sem impedir a integração ou os testes. Sua manutenção não foi realizada nesta etapa.

## 5. Situação da modelagem

O modelo contempla as cinco tabelas da aplicação e preserva a base original, a base tratada, as transformações e as inconsistências. A atualização foi baseada nos models Django, na migração aplicada e na execução da integração. A conferência física detalhada das novas tabelas e a visualização dos diagramas atualizados ainda não foram realizadas.

## 6. Registro da sessão — 20/11/2026

1. Consulta das 13 tabelas existentes no banco.
2. Identificação de Vendedor e Cliente como tabelas de negócio.
3. Consulta de atributos, tipos, chaves e restrições.
4. Confirmação do relacionamento 1:N.
5. Elaboração do MER conceitual e DER em Mermaid.
6. Visualização dos diagramas no VS Code e correção de ligações duplicadas.

O aviso de collation foi identificado e sua correção ficou pendente. MER e DER iniciais elaborados e visualizados no repositório pessoal.

## 7. Atualização da modelagem — 22/11/2026

Inclusão da tabela Auditoria, implementada por Sarah Vilanova, com seus atributos, chave primária e identificação textual do cliente. Preservação do relacionamento Vendedor–Cliente, sem acrescentar chaves estrangeiras inexistentes. A documentação passou a contemplar três tabelas.

**Registro técnico:** Neidiman Raposo Lima — 22/11/2026.

## 8. Atualização da modelagem — 24/11/2026

- Inclusão dos modelos ClienteOriginal e Inconsistencia.
- Inclusão da data de registro na Auditoria.
- Aplicação da migração 0006.
- Atualização da integração PostgreSQL para utilizar o ORM Django.
- Remoção autorizada do cliente de teste TESTE002 e do vendedor de teste sem clientes vinculados.
- Integração concluída com os 296 registros indicados na seção 4.
- Aprovação dos 26 testes existentes do ETL e dos 40 testes existentes da API, totalizando 66.
- Registro das duas novas entidades no Django Admin; `python manage.py check` sem problemas.
- Atualização do MER e do DER para cinco entidades.

**Registro técnico:** Neidiman Raposo Lima — 24/11/2026.
