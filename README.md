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

- 🐍 **Tratamento de dados:** processamento, padronização e auditoria com Python e Pandas.
- 🌐 **API REST:** desenvolvimento de uma aplicação Django REST Framework, com persistência em PostgreSQL.

As duas frentes estão sendo desenvolvidas em paralelo, com integração prevista para a etapa final.

---

## 🛠️ Tecnologias utilizadas

| Tecnologia | Finalidade |
|---|---|
| 🐍 **Python** | Desenvolvimento das rotinas de processamento e validação |
| 🐼 **Pandas** | Leitura, análise e tratamento dos dados |
| 🐘 **PostgreSQL** | Persistência dos dados na aplicação |
| 🌐 **Django** | Desenvolvimento da aplicação web |
| 🔗 **Django REST Framework** | Construção da API REST |
| 📍 **ViaCEP** | Consulta e conferência de endereços |
| 🔧 **Git e GitHub** | Controle de versões e colaboração |

---

## 📁 Estrutura do projeto

A estrutura da etapa de tratamento de dados está organizada da seguinte forma:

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
│   └── comparar_enderecos.py
│
├── 📂 documentacao
│   └── Documentos técnicos de análise e validação
│
├── README.md
└── requirements.txt
```

> **📌 Observação:** os componentes da aplicação Django estão sendo desenvolvidos em branch específica. A estrutura acima representa a etapa de tratamento de dados.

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

---

## 🌐 API REST e integração

O projeto contempla o desenvolvimento de uma **API REST utilizando Django REST Framework**, com persistência de dados em PostgreSQL.

A aplicação tem como finalidade disponibilizar e gerenciar informações cadastrais de clientes e vendedores.

### 🔄 Etapas de integração

- [x] Desenvolvimento das rotinas de tratamento e auditoria.
- [x] Geração dos arquivos CSV tratados.
- [x] Desenvolvimento inicial da API Django.
- [ ] Integração dos dados tratados com PostgreSQL.
- [ ] Integração completa entre as rotinas de processamento e a API.
- [ ] Execução e validação dos testes de integração.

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

**3. Comparação dos endereços**

```bash
python scripts/comparar_enderecos.py
```

As dependências estão relacionadas no arquivo `requirements.txt`.

---

## 🚀 Próximas etapas

- [ ] Integrar os componentes de tratamento de dados e Django.
- [ ] Configurar e validar a persistência dos dados tratados em PostgreSQL.
- [ ] Revisar e concluir os endpoints necessários.
- [ ] Executar testes de integração.
- [ ] Consolidar a documentação técnica.
- [ ] Preparar a apresentação final.

---

## 👩‍💻 Equipe

| Integrante | Área de atuação |
|---|---|
| **Neidiman Raposo Lima** | Tratamento, padronização, validação e auditoria de dados |
| **Sarah Vilanova** | Desenvolvimento da API Django REST Framework |

---

## 🎓 Instituição

**Instituto Federal de Brasília — IFB**

**Programa Bolsa Futuro Digital**

📌 **Projeto Integrador 02 — Primora**

---

<div align="center">

**🌷 Primora | Organização, qualidade e confiabilidade dos dados**

</div>