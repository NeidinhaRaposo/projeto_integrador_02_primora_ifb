# Modelagem do Banco de Dados — Primora

**Data:** 20/11/2026  
**Banco de dados:** PostgreSQL — `primora_db`

## 1. Objetivo

Documentar o Modelo Entidade-Relacionamento (MER) e o Diagrama Entidade-Relacionamento (DER) do Projeto Integrador Primora, conforme solicitado pelo professor.

A modelagem inicial, elaborada em 20/11/2026, considerou as entidades de negócio `vendas_vendedor` e `vendas_cliente`.

Na revisão de 22/11/2026, foi incorporada à documentação a tabela `vendas_auditoria`, implementada por Sarah Vilanova para armazenar os registros de auditoria do ETL.

A tabela de auditoria integra a estrutura do banco, mas não possui relacionamento por chave estrangeira com as tabelas de clientes e vendedores.

As tabelas internas do Django, relacionadas à autenticação, às permissões, às sessões e à administração, não fazem parte do modelo de negócio apresentado.

## 2. MER — Modelo Entidade-Relacionamento

### Entidade: Vendedor

Representa os vendedores responsáveis pelo atendimento aos clientes.

| Atributo | Descrição |
|---|---|
| `id_vendedor` | Identificador único do vendedor. |
| `nome_vendedor` | Nome do vendedor. |

**Identificador:** `id_vendedor`.

### Entidade: Cliente

Representa os clientes cadastrados no sistema.

| Atributo | Descrição |
|---|---|
| `id` | Identificador interno do registro. |
| `id_cliente` | Código único do cliente. |
| `razao_social` | Razão social do cliente. |
| `cnpj_normalizado` | CNPJ sem pontuação. |
| `telefone_normalizado` | Telefone tratado. |
| `email` | Endereço eletrônico. |
| `bairro_normalizado` | Bairro padronizado. |
| `cep_normalizado` | CEP sem pontuação. |
| `data_cadastro_normalizado` | Data de cadastro. |
| `vendedor_id` | Referência ao vendedor responsável. |

**Identificador:** `id`.

**Regra de unicidade adicional:** `id_cliente` não pode ser repetido.

### Entidade: Auditoria

Representa os registros de auditoria das transformações realizadas pelo ETL.

| Atributo | Descrição |
|---|---|
| `id` | Identificador único do registro de auditoria. |
| `id_cliente` | Código do cliente relacionado ao tratamento, armazenado como texto. |
| `campo_alterado` | Campo que passou pelo tratamento. |
| `valor_original` | Valor antes do tratamento. |
| `valor_tratado` | Valor após o tratamento. |
| `motivo_alteracao` | Critério utilizado para justificar a alteração. |

**Identificador:** `id`.

**Observação:** a entidade Auditoria não possui chave estrangeira para Cliente ou Vendedor. O campo `id_cliente` permite identificar o cliente associado ao registro, mas não estabelece um relacionamento formal no banco de dados.

### Relacionamento: Vendedor atende Cliente

Um vendedor pode estar associado a vários clientes.

Cada cliente deve estar associado a exatamente um vendedor.

**Cardinalidade:** Vendedor (1) → (N) Cliente.

### Representação visual do MER

```mermaid
flowchart LR
V["VENDEDOR"] ---|"1"| R{"ATENDE"}
R ---|"N"| C["CLIENTE"]
```

## 3. DER — Diagrama Entidade-Relacionamento

O DER representa as tabelas físicas do PostgreSQL, seus atributos e as respectivas chaves.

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
    }
```

### 3.1. Chaves e relacionamento

- **PK de `vendas_vendedor`:** `id_vendedor`.
- **PK de `vendas_cliente`:** `id`.
- **Restrição UNIQUE de `vendas_cliente`:** `id_cliente`.
- **FK de `vendas_cliente`:** `vendedor_id`, que referencia `vendas_vendedor(id_vendedor)`.
- **PK de `vendas_auditoria`:** `id`.
- **Campo de identificação do cliente na auditoria:** `id_cliente`, armazenado como texto, sem restrição de chave estrangeira.

### 3.2. Campos obrigatórios

Na tabela `vendas_vendedor`, os campos `id_vendedor` e `nome_vendedor` são obrigatórios.

Na tabela `vendas_cliente`, são obrigatórios `id`, `id_cliente`, `razao_social`, `cnpj_normalizado`, `data_cadastro_normalizado` e `vendedor_id`.

Os demais campos permitem valores nulos.

Na tabela `vendas_auditoria`, o campo `id` é a chave primária, gerada automaticamente pelo banco.

Os demais campos são utilizados para identificar o cliente, registrar a transformação realizada pelo ETL e documentar o motivo da alteração.

A obrigatoriedade desses campos deverá ser considerada conforme as restrições definidas no modelo Django.

## 4. Verificação da estrutura

As estruturas foram consultadas diretamente no PostgreSQL em 20/11/2026, utilizando os comandos:

```bash
sudo -u postgres psql -P pager=off -d primora_db -c "\d vendas_cliente"
sudo -u postgres psql -P pager=off -d primora_db -c "\d vendas_vendedor"
```

As consultas confirmaram as chaves primárias, a restrição de unicidade e o relacionamento entre as duas tabelas.

Durante a consulta, o PostgreSQL apresentou um aviso de incompatibilidade entre a versão de *collation* registrada no banco (2.39) e a disponibilizada pelo sistema operacional (2.43).

O aviso não impediu as consultas. Sua correção não foi realizada nesta etapa, para evitar alterações desnecessárias no banco durante a elaboração dos modelos.

## 5. Situação da modelagem

O MER e o DER foram elaborados com base na estrutura das duas tabelas de negócio existentes no banco consultado.

A documentação deverá ser conferida novamente caso sejam acrescentadas novas entidades ou alterados os relacionamentos antes da entrega final.

## 6. Registro da sessão — 20/11/2026

### Atividades realizadas

1. Consulta das 13 tabelas existentes no banco `primora_db`.
2. Identificação das duas tabelas de negócio: `vendas_cliente` e `vendas_vendedor`.
3. Consulta das estruturas das duas tabelas, incluindo atributos, tipos, chaves e restrições.
4. Confirmação do relacionamento de cardinalidade 1:N entre vendedores e clientes.
5. Elaboração do MER conceitual com representação gráfica em Mermaid.
6. Elaboração do DER com atributos, chaves primárias, chave estrangeira e restrição de unicidade.
7. Verificação dos dois diagramas na visualização Markdown do VS Code.
8. Correção da representação gráfica do MER para evitar ligações duplicadas.

### Ocorrência identificada

O PostgreSQL apresentou um aviso de incompatibilidade entre as versões de collation 2.39 e 2.43.

As consultas foram concluídas normalmente. A correção do aviso ficou pendente de avaliação.

### Resultado

MER e DER elaborados e visualizados com sucesso no repositório pessoal.

A modelagem representa as duas tabelas de negócio identificadas no banco consultado. Caso a estrutura do projeto final seja alterada, os modelos deverão ser revisados.

---

## 7. Atualização da modelagem — 22/11/2026

### Objetivo

Atualizar a documentação do MER e do DER para incluir a tabela `vendas_auditoria`, identificada na implementação da API desenvolvida por Sarah Vilanova.

### Atividades realizadas

1. Atualização da descrição da modelagem para contemplar a tabela de auditoria.
2. Inclusão da entidade Auditoria no MER, com seus atributos e respectivas descrições.
3. Atualização do DER em Mermaid para representar as três tabelas da aplicação.
4. Documentação da chave primária da tabela `vendas_auditoria`.
5. Esclarecimento de que o campo `id_cliente` da auditoria é armazenado como texto e não constitui chave estrangeira.
6. Complementação da seção de campos obrigatórios, preservando as informações anteriormente verificadas.

### Resultado

A documentação passou a contemplar as tabelas `vendas_vendedor`, `vendas_cliente` e `vendas_auditoria`.

Foi preservado o relacionamento de cardinalidade 1:N entre Vendedor e Cliente.

A tabela Auditoria foi representada separadamente, sem relacionamentos por chave estrangeira inexistentes no banco.

As informações referentes à modelagem realizada em 20/11/2026 foram preservadas como registro histórico.

**Registro técnico:** Neidiman Raposo Lima — 22/11/2026.