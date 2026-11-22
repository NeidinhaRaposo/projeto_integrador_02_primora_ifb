# 📊 Relatório Técnico — Processo ETL

**Projeto:** Primora — Projeto Integrador 02  
**Instituição:** Instituto Federal de Brasília (IFB)  
**Responsável:** Neidiman Raposo Lima  
**Data:** 21/11/2026

## 1. Objetivo

Desenvolver um processo de extração, transformação e carga (ETL) para organizar, padronizar e validar os dados cadastrais de clientes da Distribuidora Vetor.

A solução foi implementada em Python, utilizando Pandas para manipulação dos dados, integração com a API ViaCEP para consulta de endereços e PostgreSQL para armazenamento das informações tratadas.

## 2. Extração dos dados

Os dados foram extraídos de um arquivo CSV contendo **47 clientes e 11 campos cadastrais**.

A análise inicial identificou inconsistências de formatação, ausência de CEPs e divergências em informações cadastrais.

Os dados originais foram preservados para permitir a comparação com os resultados do tratamento.

## 3. Transformação e padronização

O processo de transformação contemplou:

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

Foram registrados **15 resultados distintos**, sendo:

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

A carga inicial registrou **47 clientes**, e as execuções posteriores foram utilizadas para verificar o comportamento da integração, sem gerar novas inserções duplicadas.

A modelagem do banco e os procedimentos de integração foram documentados separadamente.

## 7. Testes e validação

Foram implementados **26 testes automatizados**, distribuídos entre:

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

As principais decisões adotadas foram:

1. Preservar os arquivos originais.
2. Registrar as transformações para fins de auditoria.
3. Padronizar a leitura e gravação dos arquivos CSV com ponto e vírgula.
4. Não modificar automaticamente dados com possíveis conflitos de localização.
5. Preservar os CNPJs originais, mesmo quando matematicamente inválidos.
6. Evitar inserções duplicadas no PostgreSQL.
7. Organizar os testes automatizados em arquivos separados por funcionalidade.

## 9. Conclusão

O processo ETL foi desenvolvido e validado, contemplando extração, tratamento, padronização, auditoria e integração dos dados cadastrais ao PostgreSQL.

Os resultados demonstram o funcionamento das rotinas implementadas, com preservação dos dados originais e documentação das decisões técnicas.

A integração com os demais componentes do Projeto Primora será considerada na etapa de integração geral do sistema.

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

