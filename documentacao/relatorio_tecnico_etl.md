# 📊 Relatório Técnico — Processo ETL

**Projeto:** Primora — Projeto Integrador 02  
**Instituição:** Instituto Federal de Brasília (IFB)  
**Responsável:** Neidiman Raposo Lima  
**Data:** 21/11/2026  
**Última atualização:** 24/11/2026

## 1. Objetivo

Desenvolver um processo de extração, transformação e carga (ETL) para organizar, padronizar e validar os dados cadastrais de clientes da Distribuidora Vetor.

A solução foi implementada em Python, utilizando Pandas para manipulação dos dados, integração com a API ViaCEP para consulta de endereços e PostgreSQL para armazenamento das informações tratadas.

## 2. Extração dos dados

Os dados foram extraídos de um arquivo CSV contendo **47 clientes e 11 campos cadastrais**.

A análise inicial identificou inconsistências de formatação, ausência de CEPs e divergências em informações cadastrais.

Os dados originais foram preservados para permitir a comparação com os resultados do tratamento.

## 3. Transformação e padronização

| Operação | Quantidade |
|---|---:|
| Bairros padronizados | 33 |
| Telefones padronizados | 25 |
| Datas padronizadas | 24 |
| CNPJs formatados | 9 |
| **Transformações auditadas** | **91** |

Também foram identificadas **14 ocorrências na auditoria de e-mails**.

As transformações foram registradas em arquivos específicos de auditoria, permitindo identificar os valores originais e tratados.

## 4. Validação de CEPs e endereços

A consulta de CEPs foi implementada utilizando a API ViaCEP.

Foram registrados **15 resultados distintos**:

- 12 CEPs encontrados;
- 2 CEPs não encontrados;
- 1 CEP inválido.

A auditoria de endereços identificou **28 diferenças de nomenclatura dos bairros** e **3 possíveis conflitos de localização**.

Por segurança e integridade dos dados, os registros com possíveis conflitos não foram alterados automaticamente.

## 5. Validação de CNPJs

Os 47 CNPJs analisados apresentaram 14 dígitos, mas nenhum foi considerado matematicamente válido.

A decisão técnica foi padronizar a apresentação dos valores sem substituir os dados originais por números fictícios.

Essa abordagem preserva a rastreabilidade das informações e evita a criação de dados cadastrais artificiais.

## 6. Carga no PostgreSQL

Os dados tratados foram integrados ao PostgreSQL.

A carga inicial registrou **47 clientes**, e as execuções posteriores foram utilizadas para verificar o comportamento da integração anterior, sem gerar novas inserções duplicadas.

A modelagem do banco e os procedimentos de integração foram documentados separadamente. A implementação atualizada está descrita na seção 11.

## 7. Testes e validação

| Funcionalidade | Testes |
|---|---:|
| Padronização de bairros | 4 |
| Padronização de telefones | 5 |
| Padronização de datas | 7 |
| Padronização de CNPJs | 5 |
| Consulta e validação de CEPs | 5 |
| **Total** | **26** |

Todos os testes executados foram aprovados.

Os testes de CEP utilizaram respostas simuladas da API, permitindo verificar os cenários sem depender de conexão com a internet.

## 8. Decisões técnicas

1. Preservar os arquivos originais.
2. Registrar as transformações para fins de auditoria.
3. Padronizar a leitura e gravação dos arquivos CSV com ponto e vírgula.
4. Não modificar automaticamente dados com possíveis conflitos de localização.
5. Preservar os CNPJs originais, mesmo quando matematicamente inválidos.
6. Evitar inserções duplicadas no PostgreSQL.
7. Organizar os testes automatizados em arquivos separados por funcionalidade.

## 9. Conclusão da sessão de 21/11/2026

O processo ETL foi desenvolvido e validado, contemplando extração, tratamento, padronização, auditoria e integração dos dados cadastrais ao PostgreSQL.

Os resultados demonstram o funcionamento das rotinas verificadas, com preservação dos dados originais e documentação das decisões técnicas.

A integração com os demais componentes do Projeto Primora foi considerada nas sessões posteriores.

---

## 10. Atualização da integração — 22/11/2026

### Objetivo

Registrar os resultados da verificação da integração entre a API Django REST Framework, desenvolvida por Sarah Vilanova, e o banco de dados PostgreSQL utilizado pelo Projeto Primora.

### Atividades verificadas

1. Confirmação do funcionamento da conexão entre a API Django e o PostgreSQL.
2. Consulta ao endpoint `/api/clientes/`, com resposta HTTP 200 OK.
3. Consulta ao endpoint `/api/vendedores/`, com resposta HTTP 200 OK.
4. Verificação da tabela `vendas_cliente`, que apresentou 48 registros.
5. Identificação dos 47 clientes provenientes do processo ETL e de um registro adicional de teste, identificado como `TESTE002`.

### Resultado

A integração entre a API Django e o PostgreSQL foi verificada com sucesso em 22/11/2026.

Os resultados são consistentes com os 47 clientes tratados pelo ETL e um cliente adicional de teste.

A conferência individual de todos os 47 clientes não foi realizada nesta sessão.

Os 26 testes automatizados do ETL permanecem documentados separadamente dos 40 testes automatizados da API.

Esta atualização complementa o relatório técnico de 21/11/2026, preservando os resultados e as decisões técnicas originalmente registrados.

**Registro técnico:** Neidiman Raposo Lima — 22/11/2026.

---

## 11. Consolidação técnica — 24/11/2026

### 11.1. Tratamento e validação

Foi revisado o script `scripts/tratamento_dados.py`, com nova execução do ETL. Foram mantidas as 91 transformações auditadas e as 14 ocorrências de e-mail. Foi registrada uma inconsistência adicional: bairro ausente no cliente `CLI0047`.

O script `scripts/validar_cnpjs.py` foi complementado com verificação dos dígitos verificadores, formato e duplicidade, além da exportação da auditoria.

| Verificação de CNPJ | Resultado |
|---|---:|
| Analisados | 47 |
| Matematicamente válidos | 0 |
| Matematicamente inválidos | 47 |
| Fora do formato | 0 |
| Duplicados | 0 |

A validação matemática não equivale à confirmação cadastral perante a Receita Federal. Não foi realizada consulta cadastral externa.

### 11.2. Arquivos de saída

| Arquivo em `dados/tratados/` | Finalidade |
|---|---|
| `clientes_tratados.csv` | Dados padronizados |
| `auditoria_tratamento.csv` | Transformações realizadas |
| `auditoria_emails.csv` | Ocorrências de e-mail |
| `auditoria_cnpjs.csv` | Inconsistências de CNPJ |
| `auditoria_inconsistencias.csv` | Inconsistências adicionais |
| `auditoria_enderecos.csv` | Análise de endereços |
| `validacao_ceps.csv` | Resultados das consultas de CEP |

O CSV original permanece preservado em `dados/02-clientes_distribuidora_vetor.csv`.

### 11.3. Integração e modelagem

O script `scripts/integracao_postgresql.py` passou a utilizar o ORM do Django e a configuração compartilhada da aplicação. Foram acrescentados os modelos `ClienteOriginal` e `Inconsistencia` em `vendas/models.py`, bem como o campo `data_registro` em `Auditoria`. A migração `0006_clienteoriginal_inconsistencia_and_more` foi aplicada com sucesso.

A integração utiliza uma transação atômica e `get_or_create`, preservando registros existentes. Esse comportamento não atualiza automaticamente clientes anteriormente cadastrados. Os horários registrados correspondem à inserção no banco, não necessariamente ao momento da transformação original.

O cliente `TESTE002` e o vendedor de teste sem clientes associados foram removidos mediante autorização, para manter a base de demonstração restrita aos dados do projeto.

| Tabela | Registros confirmados |
|---|---:|
| `vendas_vendedor` | 5 |
| `vendas_clienteoriginal` | 47 |
| `vendas_cliente` | 47 |
| `vendas_auditoria` | 91 |
| `vendas_inconsistencia` | 106 |
| **Total** | **296** |

As 106 ocorrências compreendem 47 de CNPJ, 14 de e-mail, uma de bairro ausente e 44 de endereços. São ocorrências, não clientes distintos. Valores retornados na comparação de endereços não representam necessariamente correções aplicadas ao cadastro.

As duas novas entidades foram registradas no Django Admin. O MER e o DER foram atualizados para representar as cinco tabelas, mantendo a única chave estrangeira de negócio entre Cliente e Vendedor.

### 11.4. Testes executados

| Comando | Resultado |
|---|---|
| `python scripts/integracao_postgresql.py` | Integração concluída com sucesso |
| `python manage.py test` | 40 testes aprovados |
| `python -m unittest discover -s testes -v` | 26 testes aprovados |
| `python manage.py check` | Nenhum problema identificado |

**Total: 66 testes automatizados existentes aprovados.** A execução dessas suítes não comprova cobertura integral das novas rotinas, modelos e importações.

### 11.5. Ambiente e documentação

A autenticação do PostgreSQL foi recuperada mediante correção da configuração local em `.env`, sem inclusão de credenciais no repositório. O README principal foi atualizado com instruções de instalação, configuração, migração, importação e execução. Os arquivos `requirements.txt` e `.env.example` foram conferidos.

### 11.6. Limitações e verificações pendentes

- Consulta cadastral externa de CNPJ e testes específicos da validação matemática.
- Testes específicos das novas regras de tratamento, modelos e importação, incluindo reexecução completa da integração atualizada.
- Instalação limpa em outro computador e conferência individual dos dados já existentes no banco em relação ao CSV atualizado.
- Conferência visual dos diagramas atualizados e avaliação do aviso de collation do PostgreSQL, que não impediu as operações.

**Registro técnico:** Neidiman Raposo Lima — 24/11/2026.
