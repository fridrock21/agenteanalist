# agenteanalist
agent for automated data and database analysis
# 🤖 AI Data Analyst

Agente inteligente para análise de dados utilizando Python,
SQL, Inteligência Artificial e Docker.

![Status](https://img.shields.io/badge/Status-Planejamento-yellow)
![Python](https://img.shields.io/badge/Python-3.12-blue)
![Docker](https://img.shields.io/badge/Docker-Container-blue)
![Database](https://img.shields.io/badge/Database-SQLite-green)

---

## 📑 Sumário

1. [Descrição do Projeto](#1-descrição-do-projeto)
2. [Objetivo Geral](#2-objetivo-geral)
3. [Objetivos Específicos](#3-objetivos-específicos)
4. [Escopo do Projeto](#4-escopo-do-projeto)
5. [Requisitos Funcionais](#5-requisitos-funcionais)
6. [Requisitos Não Funcionais](#6-requisitos-não-funcionais)
7. [Tecnologias](#7-tecnologias)
8. [Arquitetura](#8-arquitetura)
9. [Fluxo de Dados](#9-fluxo-de-dados)
10. [Estrutura do Projeto](#10-estrutura-do-projeto)
11. [Ambiente de Desenvolvimento](#11-ambiente-de-desenvolvimento)
12. [Instalação das Dependências](#12-instalação-das-dependências)
13. [Variáveis de Ambiente](#13-variáveis-de-ambiente)
14. [Execução da Aplicação](#14-execução-da-aplicação)
15. [Docker](#15-docker)
16. [Segurança](#16-segurança)
17. [Testes](#17-testes)
18. [Roadmap](#18-roadmap)
19. [Versionamento](#19-versionamento)
20. [Documentação Técnica](#20-documentação-técnica)
21. [Referências Oficiais](#21-referências-oficiais)
22. [Melhorias Futuras](#22-melhorias-futuras)
23. [Autor](#23-autor)

---

## 1. Descrição do Projeto

O AI Data Analyst é um projeto de desenvolvimento de um
agente de inteligência artificial especializado em análise
de dados.

A aplicação permitirá importar arquivos, realizar tratamentos,
armazenar informações em bancos de dados relacionais e executar
análises utilizando linguagem natural.

O projeto integrará Engenharia de Dados, Análise de Dados,
Inteligência Artificial e práticas de DevOps.

A aplicação será desenvolvida em Python e preparada para
execução em contêineres Docker.

### Status atual

🚧 Projeto em fase de planejamento e desenvolvimento inicial.

As funcionalidades, a arquitetura e os comandos de execução
descritos neste documento representam a implementação planejada
e serão validados durante o desenvolvimento.

---

## 2. Objetivo Geral

Desenvolver um agente de inteligência artificial capaz de
automatizar processos de análise de dados, permitindo que
usuários obtenham informações, indicadores, gráficos e
relatórios por meio de perguntas em linguagem natural.

---

## 3. Objetivos Específicos

- Desenvolver habilidades em programação Python.
- Implementar processos de engenharia de dados.
- Realizar a extração, transformação e carga de dados.
- Trabalhar com bancos de dados relacionais.
- Implementar consultas SQL.
- Integrar modelos de linguagem.
- Desenvolver um agente de inteligência artificial.
- Criar visualizações interativas.
- Desenvolver uma interface web.
- Implementar testes automatizados.
- Utilizar controle de versão com Git.
- Documentar todas as etapas do desenvolvimento.
- Criar imagens Docker.
- Executar a aplicação em contêineres.
- Implementar práticas de integração contínua.

---

## 4. Escopo do Projeto

### 4.1 Entrada de dados

A aplicação deverá permitir a entrada de dados por meio de:

- Arquivos CSV.
- Arquivos Excel.
- Banco de dados SQLite.

### 4.2 Processamento

- Leitura de arquivos.
- Identificação dos tipos de dados.
- Identificação de valores ausentes.
- Identificação de registros duplicados.
- Padronização dos nomes das colunas.
- Conversão dos tipos de dados.
- Tratamento de inconsistências.
- Validação dos dados.
- Armazenamento em banco de dados.

### 4.3 Análise de dados

- Estatística descritiva.
- Cálculo de indicadores.
- Agrupamento de informações.
- Análise temporal.
- Comparação entre períodos.
- Identificação de tendências.
- Identificação de possíveis anomalias.

### 4.4 Inteligência Artificial

- Interpretação de perguntas em linguagem natural.
- Identificação das ferramentas necessárias.
- Geração de consultas SQL.
- Interpretação dos resultados.
- Geração de respostas contextualizadas.
- Sugestão de visualizações.

### 4.5 Saída de dados

- Tabelas.
- Gráficos interativos.
- Indicadores de desempenho.
- Relatórios.
- Respostas em linguagem natural.

---

## 5. Requisitos Funcionais

Os requisitos funcionais representam as funcionalidades
que o sistema deverá executar.

| Código | Requisito | Prioridade | Status |
|---|---|---|---|
| RF01 | Importar arquivos CSV | Alta | Pendente |
| RF02 | Importar arquivos Excel | Média | Pendente |
| RF03 | Visualizar dados importados | Alta | Pendente |
| RF04 | Identificar valores nulos | Alta | Pendente |
| RF05 | Identificar registros duplicados | Alta | Pendente |
| RF06 | Realizar tratamento de dados | Alta | Pendente |
| RF07 | Armazenar dados em SQLite | Alta | Pendente |
| RF08 | Executar consultas SQL de leitura | Alta | Pendente |
| RF09 | Calcular indicadores | Alta | Pendente |
| RF10 | Gerar estatísticas descritivas | Alta | Pendente |
| RF11 | Interpretar linguagem natural | Alta | Pendente |
| RF12 | Gerar consultas SQL com IA | Alta | Pendente |
| RF13 | Validar consultas geradas pela IA | Alta | Pendente |
| RF14 | Gerar gráficos interativos | Média | Pendente |
| RF15 | Disponibilizar interface de chat | Alta | Pendente |
| RF16 | Gerar relatórios | Média | Pendente |
| RF17 | Exportar resultados | Média | Pendente |
| RF18 | Exibir mensagens de erro | Alta | Pendente |
| RF19 | Consultar estrutura das tabelas | Alta | Pendente |
| RF20 | Registrar operações da aplicação | Média | Pendente |

---

## 6. Requisitos Não Funcionais

Os requisitos não funcionais representam as características
de qualidade, segurança e operação do sistema.

| Código | Requisito | Categoria |
|---|---|---|
| RNF01 | Utilizar Python | Tecnologia |
| RNF02 | Utilizar ambiente virtual | Isolamento |
| RNF03 | Executar em contêiner Docker | Portabilidade |
| RNF04 | Proteger credenciais de acesso | Segurança |
| RNF05 | Manter código versionado | Manutenção |
| RNF06 | Possuir documentação técnica | Documentação |
| RNF07 | Implementar testes automatizados | Qualidade |
| RNF08 | Seguir boas práticas da PEP 8 | Qualidade |
| RNF09 | Persistir dados fora do contêiner | Persistência |
| RNF10 | Possuir interface intuitiva | Usabilidade |
| RNF11 | Restringir consultas do agente à leitura | Segurança |
| RNF12 | Permitir reprodução do ambiente | Infraestrutura |
| RNF13 | Manter dependências versionadas | Manutenção |
| RNF14 | Limitar o tamanho dos arquivos enviados | Segurança |
| RNF15 | Evitar exposição de dados sensíveis | Privacidade |

---

## 7. Tecnologias

### 7.1 Desenvolvimento

| Tecnologia | Finalidade |
|---|---|
| Python 3.12 | Linguagem de programação |
| GitHub Codespaces | Ambiente de desenvolvimento online |
| VS Code | Editor de código |
| Linux | Sistema operacional |
| Git | Controle de versão |
| GitHub | Hospedagem do código |
| Venv | Ambiente virtual |
| Pip | Gerenciamento de dependências |
| Jupyter Notebook | Exploração de dados |

### 7.2 Engenharia e análise de dados

| Tecnologia | Finalidade |
|---|---|
| Pandas | Manipulação de dados |
| NumPy | Operações matemáticas |
| OpenPyXL | Leitura de arquivos Excel |
| SQLite | Banco de dados relacional |
| SQLAlchemy | Conexão e operações com banco |
| SQL | Consultas e agregações |

### 7.3 Inteligência Artificial

| Tecnologia | Finalidade |
|---|---|
| LangChain | Desenvolvimento do agente |
| Gemini | Modelo de linguagem inicialmente previsto |
| Python Dotenv | Carregamento de variáveis de ambiente |
| Pydantic | Validação e estruturação de dados |

### 7.4 Visualização e interface

| Tecnologia | Finalidade |
|---|---|
| Streamlit | Interface web |
| Plotly | Gráficos interativos |

### 7.5 DevOps e qualidade

| Tecnologia | Finalidade |
|---|---|
| Docker | Conteinerização |
| Docker Compose | Configuração e execução de serviços |
| GitHub Actions | Integração contínua |
| Pytest | Testes automatizados |
| Ruff | Verificação e formatação do código |

---

## 8. Arquitetura

A aplicação será organizada em módulos independentes,
permitindo manutenção, testes e expansão das funcionalidades.

### 8.1 Arquitetura geral

```mermaid
flowchart TD

    A[Usuário] --> B[Interface Streamlit]

    subgraph Docker Container

        B --> C[Upload de arquivos]
        B --> D[Chat]

        C --> E[Pandas]
        E --> F[Tratamento de dados]
        F --> G[SQLAlchemy]
        G --> H[(SQLite)]

        D --> I[Agente LangChain]

        I --> J[Validação SQL]
        J --> K[Executor de leitura]
        K --> H

        I --> L[Análise de dados]
        L --> M[Plotly]

        M --> B
        I --> B

    end

    I <--> N[API Gemini]
    H --> O[Volume persistente]
```

### 8.2 Camadas da aplicação

| Camada | Responsabilidade |
|---|---|
| Apresentação | Interface e interação com usuário |
| Ingestão | Recebimento e leitura de arquivos |
| Processamento | Limpeza e transformação |
| Persistência | Armazenamento dos dados |
| Análise | Cálculos e indicadores |
| Inteligência Artificial | Interpretação e seleção de ferramentas |
| Visualização | Construção de gráficos |
| Infraestrutura | Docker e ambiente de execução |

---

## 9. Fluxo de Dados

### 9.1 Processo ETL

ETL significa Extract, Transform and Load.

- Extract: extração dos dados.
- Transform: transformação dos dados.
- Load: carregamento dos dados.

```mermaid
flowchart LR

    A[CSV ou Excel] --> B[Extract]
    B --> C[Transform]
    C --> D[Load]
    D --> E[(SQLite)]
```

### 9.2 Fluxo de processamento

1. O usuário realiza o upload de um arquivo.
2. A aplicação valida o formato e o tamanho.
3. O Pandas realiza a leitura.
4. Os dados são convertidos em DataFrame.
5. A aplicação identifica inconsistências.
6. Os tratamentos definidos são aplicados.
7. Os dados são validados.
8. Os dados são armazenados no SQLite.
9. As informações ficam disponíveis para análise.

### 9.3 Fluxo do agente inteligente

```mermaid
flowchart TD

    A[Pergunta do usuário] --> B[Agente LangChain]
    B --> C[Modelo de linguagem]
    C --> D[Seleção da ferramenta]
    D --> E[Geração de SQL]
    E --> F{Consulta permitida?}

    F -->|Sim| G[Execução em modo leitura]
    F -->|Não| H[Rejeitar consulta]

    G --> I[Resultado]
    I --> J[Interpretação]
    J --> K[Resposta ao usuário]
    H --> K
```

### 9.4 Exemplos de perguntas

- Qual foi o faturamento total?
- Qual produto apresentou maior volume de vendas?
- Qual é o ticket médio?
- Quantos clientes realizaram compras?
- Qual foi o crescimento mensal?
- Existem registros duplicados?
- Quais colunas possuem valores ausentes?
- Qual região apresentou melhor desempenho?
- Gere um gráfico das vendas por mês.
- Compare os resultados dos últimos dois períodos.

---

## 10. Estrutura do Projeto

Estrutura planejada para o repositório.

```text
ai-data-analyst/
│
├── .devcontainer/
│   └── devcontainer.json
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── samples/
│
├── database/
│   └── analytics.db
│
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── ingestion.py
│   ├── cleaning.py
│   ├── database.py
│   ├── analytics.py
│   ├── visualization.py
│   ├── validation.py
│   ├── tools.py
│   └── agent.py
│
├── prompts/
│   └── analyst.md
│
├── notebooks/
│   └── exploracao.ipynb
│
├── tests/
│   ├── test_ingestion.py
│   ├── test_cleaning.py
│   ├── test_database.py
│   ├── test_analytics.py
│   ├── test_validation.py
│   └── test_agent.py
│
├── docs/
│   ├── 01-ambiente.md
│   ├── 02-arquitetura.md
│   ├── 03-ingestao.md
│   ├── 04-tratamento.md
│   ├── 05-banco-de-dados.md
│   ├── 06-analise.md
│   ├── 07-agente-ia.md
│   ├── 08-interface.md
│   ├── 09-docker.md
│   ├── 10-testes.md
│   └── 11-deploy.md
│
├── app.py
├── Dockerfile
├── compose.yaml
├── .dockerignore
├── .gitignore
├── .env.example
├── requirements.txt
├── requirements-dev.txt
├── CHANGELOG.md
└── README.md
```

### 10.1 Responsabilidade dos diretórios

| Diretório | Responsabilidade |
|---|---|
| .devcontainer | Configuração do ambiente de desenvolvimento |
| .github | Automação de processos |
| data/raw | Dados originais |
| data/processed | Dados tratados |
| data/samples | Dados fictícios para demonstração |
| database | Arquivos do SQLite |
| src | Código-fonte |
| prompts | Instruções do agente |
| notebooks | Análises exploratórias |
| tests | Testes automatizados |
| docs | Documentação técnica |

### 10.2 Responsabilidade dos arquivos Python

| Arquivo | Responsabilidade |
|---|---|
| app.py | Inicialização da interface |
| config.py | Configurações da aplicação |
| ingestion.py | Importação de arquivos |
| cleaning.py | Limpeza e transformação |
| database.py | Conexão e persistência |
| analytics.py | Indicadores e cálculos |
| visualization.py | Criação de gráficos |
| validation.py | Validação de dados e consultas |
| tools.py | Ferramentas disponíveis para o agente |
| agent.py | Configuração do agente de IA |

---

## 11. Ambiente de Desenvolvimento

O desenvolvimento será realizado inicialmente no GitHub
Codespaces, permitindo a utilização de um ambiente Linux
diretamente pelo navegador.

### 11.1 Criar o Codespace

1. Acessar o repositório.
2. Clicar em Code.
3. Selecionar Codespaces.
4. Clicar em Create codespace on main.
5. Aguardar a inicialização.
6. Abrir o terminal.

### 11.2 Verificar o sistema operacional

```bash
cat /etc/os-release
```

### 11.3 Verificar o diretório atual

```bash
pwd
```

### 11.4 Listar arquivos

```bash
ls -la
```

### 11.5 Verificar o Python

```bash
python --version
```

### 11.6 Verificar o Pip

```bash
python -m pip --version
```

### 11.7 Verificar o Git

```bash
git --version
```

### 11.8 Verificar o Docker

```bash
docker --version
```

### 11.9 Verificar o Docker Compose

```bash
docker compose version
```

### 11.10 Verificar o funcionamento do Docker

```bash
docker info
```

### 11.11 Criar o ambiente virtual

```bash
python -m venv .venv
```

### 11.12 Ativar o ambiente virtual

```bash
source .venv/bin/activate
```

### 11.13 Verificar o interpretador ativo

```bash
which python
```

### 11.14 Atualizar o Pip

```bash
python -m pip install --upgrade pip
```

### 11.15 Desativar o ambiente virtual

```bash
deactivate
```

O ambiente virtual deverá permanecer ativo durante a
instalação das dependências e o desenvolvimento em Python.

---

## 12. Instalação das Dependências

### 12.1 Instalar bibliotecas de análise de dados

```bash
python -m pip install pandas numpy openpyxl
```

### 12.2 Instalar bibliotecas de banco de dados

```bash
python -m pip install sqlalchemy
```

O SQLite estará disponível por meio do módulo sqlite3
da biblioteca padrão do Python.

### 12.3 Instalar bibliotecas de IA

```bash
python -m pip install langchain langchain-google-genai
```

### 12.4 Instalar bibliotecas de visualização

```bash
python -m pip install streamlit plotly
```

### 12.5 Instalar bibliotecas de configuração

```bash
python -m pip install python-dotenv pydantic
```

### 12.6 Verificar as bibliotecas instaladas

```bash
python -m pip list
```

### 12.7 Registrar as dependências da aplicação

```bash
python -m pip freeze > requirements.txt
```

### 12.8 Instalar ferramentas de desenvolvimento

Para reproduzir o ambiente completo, utilize o arquivo versionado:

```bash
python -m pip install -r requirements-dev.txt
```

O arquivo referencia requirements.txt e inclui as dependências de desenvolvimento com versões fixadas. Veja [a documentação da Fase 04](docs/04-dependencias.md) para detalhes e resultados.

### 12.9 Reinstalar dependências em outro ambiente

```bash
python -m pip install -r requirements-dev.txt
```

### 12.10 Verificar conflitos de dependências

```bash
python -m pip check
```

---

## 13. Variáveis de Ambiente

As configurações sensíveis serão armazenadas em variáveis
de ambiente.

### 13.1 Arquivo .env.example

```env
GOOGLE_API_KEY=
DATABASE_PATH=database/analytics.db
APP_ENV=development
LOG_LEVEL=INFO
```

### 13.2 Criar arquivo local

```bash
cp .env.example .env
```

Preencher o arquivo .env com os valores necessários.

No GitHub Codespaces, as credenciais também poderão ser
configuradas utilizando Codespaces Secrets.

### 13.3 Arquivo .gitignore

```gitignore
# Ambiente virtual
.venv/
venv/

# Python
__pycache__/
*.pyc
*.pyo

# Credenciais
.env
.env.*
!.env.example

# Banco de dados
*.db
*.db-*
*.sqlite
*.sqlite3

# Dados locais
data/raw/
data/processed/

# Jupyter
.ipynb_checkpoints/

# Testes
.pytest_cache/
.coverage
htmlcov/

# Ferramentas
.ruff_cache/

# Logs
*.log

# Sistema operacional
.DS_Store
```

As credenciais reais nunca deverão ser enviadas ao
repositório.

---

## 14. Execução da Aplicação

Após a implementação da interface e instalação das
dependências, a aplicação poderá ser iniciada com o
seguinte comando.

```bash
streamlit run app.py
```

### Acesso local

```text
http://localhost:8501
```

### Acesso pelo GitHub Codespaces

1. Executar o comando de inicialização.
2. Abrir a aba Ports.
3. Localizar a porta 8501.
4. Clicar em Open in Browser.
5. Manter a visibilidade da porta como privada.

---

## 15. Docker

O Docker será utilizado para empacotar a aplicação e suas
dependências em uma imagem reproduzível.

### 15.1 Objetivos

- Padronizar o ambiente de execução.
- Isolar as dependências.
- Facilitar a distribuição.
- Reduzir problemas de compatibilidade.
- Preparar a aplicação para implantação.
- Garantir a persistência dos dados.

### 15.2 Dockerfile planejado

```dockerfile
FROM python:3.12-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

COPY requirements.txt .

RUN python -m pip install --no-cache-dir -r requirements.txt

RUN useradd --create-home appuser \
    && mkdir -p /app/database /app/data \
    && chown -R appuser:appuser /app

COPY --chown=appuser:appuser . .

USER appuser

EXPOSE 8501

CMD ["streamlit", "run", "app.py", "--server.address=0.0.0.0", "--server.port=8501"]
```

### 15.3 Arquivo .dockerignore

```text
.git
.github
.devcontainer
.venv
__pycache__
*.pyc
.env
.env.*
*.db
*.db-*
*.sqlite
*.sqlite3
data/raw
data/processed
database
notebooks
tests
docs
.pytest_cache
.ruff_cache
*.log
```

### 15.4 Construir a imagem

```bash
docker build -t ai-data-analyst:0.1.0 .
```

### 15.5 Listar imagens

```bash
docker image ls
```

### 15.6 Executar o contêiner

```bash
docker run -d \
  --name ai-data-analyst \
  -p 127.0.0.1:8501:8501 \
  --env-file .env \
  -v analytics_data:/app/database \
  -v uploaded_data:/app/data \
  ai-data-analyst:0.1.0
```

### 15.7 Verificar contêineres em execução

```bash
docker ps
```

### 15.8 Visualizar logs

```bash
docker logs -f ai-data-analyst
```

### 15.9 Parar o contêiner

```bash
docker stop ai-data-analyst
```

### 15.10 Iniciar novamente

```bash
docker start ai-data-analyst
```

### 15.11 Docker Compose

Arquivo compose.yaml.

```yaml
services:
  app:
    build: .
    image: ai-data-analyst:0.1.0

    ports:
      - "127.0.0.1:8501:8501"

    env_file:
      - .env

    volumes:
      - analytics_data:/app/database
      - uploaded_data:/app/data

    restart: unless-stopped

volumes:
  analytics_data:
  uploaded_data:
```

### 15.12 Executar com Docker Compose

O Docker Compose será uma alternativa à execução manual
com docker run.

Antes de iniciá-lo, verificar se a porta 8501 está livre.

```bash
docker compose up -d --build
```

### 15.13 Verificar os serviços

```bash
docker compose ps
```

### 15.14 Visualizar logs

```bash
docker compose logs -f
```

### 15.15 Encerrar os serviços

```bash
docker compose down
```

### 15.16 Persistência de dados

Os volumes Docker serão utilizados para preservar os
arquivos e o banco de dados após a recriação do contêiner.

A exclusão do ambiente Codespaces poderá remover os volumes
locais. Dados importantes deverão possuir uma estratégia
de backup independente.

---

## 16. Segurança

A aplicação deverá seguir boas práticas de segurança e
proteção de dados.

### 16.1 Credenciais

- Utilizar variáveis de ambiente.
- Utilizar GitHub Secrets quando aplicável.
- Não publicar chaves de API.
- Não incluir credenciais na imagem Docker.
- Não registrar informações sensíveis nos logs.

### 16.2 Banco de dados

- Utilizar consultas parametrizadas.
- Validar consultas geradas pelo agente.
- Utilizar conexão somente de leitura para o agente.
- Separar as operações de importação e consulta.
- Limitar a quantidade de registros retornados.
- Restringir o acesso às tabelas autorizadas.
- Impedir modificações não autorizadas.
- Definir limites de execução das consultas.

### 16.3 Inteligência Artificial

- Validar as entradas do usuário.
- Tratar o conteúdo dos arquivos como dados não confiáveis.
- Restringir as ferramentas disponíveis ao agente.
- Evitar execução arbitrária de código.
- Minimizar o envio de dados para APIs externas.
- Validar os resultados gerados pelo modelo.
- Informar quando os dados forem insuficientes.
- Evitar conclusões sem suporte nos dados.

### 16.4 Privacidade

- Priorizar dados fictícios durante o desenvolvimento.
- Evitar publicação de dados pessoais.
- Aplicar anonimização quando necessário.
- Respeitar os requisitos aplicáveis da LGPD.

---

## 17. Testes

O projeto utilizará testes automatizados para verificar
o funcionamento dos módulos.

### 17.1 Testes planejados

| Teste | Objetivo |
|---|---|
| Importação | Validar leitura de arquivos |
| Tratamento | Validar transformações |
| Banco de dados | Validar armazenamento |
| SQL | Validar consultas |
| Segurança | Bloquear operações não autorizadas |
| Indicadores | Verificar cálculos |
| Agente | Verificar seleção de ferramentas |
| Integração | Validar comunicação entre módulos |
| Docker | Verificar inicialização do contêiner |
| Persistência | Verificar conservação dos dados |

### 17.2 Executar testes

```bash
python -m pytest
```

### 17.3 Executar testes detalhados

```bash
python -m pytest -v
```

### 17.4 Verificar qualidade do código

```bash
ruff check .
```

### 17.5 Verificar formatação

```bash
ruff format --check .
```

---

## 18. Roadmap

O desenvolvimento será dividido em microetapas para
facilitar o aprendizado, a implementação e a documentação.

### Fase 01 — Planejamento

- [x] Criar conta no GitHub.
- [x] Criar repositório.
- [ ] Criar README.md.
- [ ] Definir o nome do projeto.
- [ ] Definir o problema.
- [ ] Definir objetivo geral.
- [ ] Definir objetivos específicos.
- [ ] Definir escopo.
- [ ] Definir requisitos funcionais.
- [ ] Definir requisitos não funcionais.
- [ ] Selecionar tecnologias.
- [ ] Desenhar arquitetura.
- [ ] Definir fluxo de dados.
- [ ] Criar pasta docs.
- [ ] Realizar commit da documentação.

### Fase 02 — Ambiente de desenvolvimento

- [ ] Criar GitHub Codespace.
- [ ] Abrir terminal Linux.
- [ ] Verificar sistema operacional.
- [ ] Verificar diretório atual.
- [ ] Listar arquivos.
- [ ] Verificar versão do Python.
- [ ] Verificar versão do Pip.
- [ ] Verificar versão do Git.
- [ ] Verificar versão do Docker.
- [ ] Verificar Docker Compose.
- [ ] Criar ambiente virtual.
- [ ] Ativar ambiente virtual.
- [ ] Atualizar Pip.
- [ ] Configurar interpretador Python.
- [ ] Criar .gitignore.
- [ ] Documentar ambiente.
- [ ] Realizar commit.

### Fase 03 — Estrutura do projeto

- [x] Criar pasta src.
- [x] Criar pasta data.
- [x] Criar pasta raw.
- [x] Criar pasta processed.
- [x] Criar pasta samples.
- [x] Criar pasta database.
- [x] Criar pasta notebooks.
- [x] Criar pasta prompts.
- [x] Criar pasta tests.
- [x] Criar arquivo app.py.
- [x] Criar arquivo __init__.py.
- [x] Criar arquivo .env.example.
- [x] Documentar estrutura.
- [x] Realizar commit.

### Fase 04 — Dependências

- [x] Instalar Pandas.
- [x] Instalar NumPy.
- [x] Instalar OpenPyXL.
- [x] Instalar SQLAlchemy.
- [x] Instalar Plotly.
- [x] Instalar Streamlit.
- [x] Instalar LangChain.
- [x] Instalar integração Gemini.
- [x] Instalar Python Dotenv.
- [x] Instalar Pydantic.
- [x] Gerar requirements.txt.
- [x] Instalar Pytest.
- [x] Instalar Ruff.
- [x] Instalar Jupyter.
- [x] Criar requirements-dev.txt.
- [x] Verificar dependências.
- [x] Documentar instalação.
- [x] Realizar commit.

**Validação:** 13 testes aprovados, Ruff sem erros e pip check sem conflitos. Consulte [Fase 04 — Dependências](docs/04-dependencias.md).

### Fase 05 — Importação de dados

- [x] Criar arquivo CSV de exemplo.
- [x] Criar ingestion.py.
- [x] Importar Pandas.
- [x] Definir caminho do arquivo.
- [x] Ler arquivo CSV.
- [x] Criar DataFrame.
- [x] Visualizar primeiras linhas.
- [x] Visualizar últimas linhas.
- [x] Verificar quantidade de registros.
- [x] Verificar quantidade de colunas.
- [x] Identificar nomes das colunas.
- [x] Identificar tipos de dados.
- [x] Implementar leitura de Excel.
- [x] Tratar erros de leitura.
- [x] Validar arquivos recebidos.
- [x] Documentar importação.
- [x] Realizar commit.

**Validação:** 15 testes de ingestão aprovados (28 no total), Ruff sem erros. Veja [a documentação de importação](docs/03-ingestao.md).

### Fase 06 — Tratamento de dados

- [ ] Criar cleaning.py.
- [ ] Identificar valores nulos.
- [ ] Identificar valores duplicados.
- [ ] Identificar inconsistências.
- [ ] Padronizar nomes das colunas.
- [ ] Remover espaços desnecessários.
- [ ] Converter datas.
- [ ] Converter valores numéricos.
- [ ] Definir regras para valores ausentes.
- [ ] Definir regras para duplicidades.
- [ ] Identificar valores atípicos.
- [ ] Validar dados tratados.
- [ ] Preservar dados originais.
- [ ] Exportar dados tratados.
- [ ] Documentar transformações.
- [ ] Realizar commit.

### Fase 07 — Banco de dados

- [ ] Criar database.py.
- [ ] Importar SQLAlchemy.
- [ ] Configurar caminho do banco.
- [ ] Criar banco SQLite.
- [ ] Criar conexão.
- [ ] Definir estrutura das tabelas.
- [ ] Definir tipos das colunas.
- [ ] Definir chaves primárias.
- [ ] Carregar DataFrame no SQLite.
- [ ] Verificar registros inseridos.
- [ ] Executar primeira consulta SELECT.
- [ ] Ler resultados com Pandas.
- [ ] Implementar filtros.
- [ ] Implementar agrupamentos.
- [ ] Implementar ordenações.
- [ ] Implementar conexão de leitura.
- [ ] Fechar conexões corretamente.
- [ ] Documentar banco de dados.
- [ ] Realizar commit.

### Fase 08 — Análise de dados

- [ ] Criar analytics.py.
- [ ] Calcular quantidade de registros.
- [ ] Calcular soma.
- [ ] Calcular média.
- [ ] Calcular mediana.
- [ ] Calcular valores mínimos.
- [ ] Calcular valores máximos.
- [ ] Calcular desvio padrão.
- [ ] Criar agrupamentos.
- [ ] Criar indicadores.
- [ ] Implementar análise temporal.
- [ ] Implementar comparação entre períodos.
- [ ] Validar resultados.
- [ ] Documentar indicadores.
- [ ] Realizar commit.

### Fase 09 — Visualização de dados

- [ ] Criar visualization.py.
- [ ] Importar Plotly.
- [ ] Criar gráfico de barras.
- [ ] Criar gráfico de linhas.
- [ ] Criar gráfico de dispersão.
- [ ] Criar histograma.
- [ ] Configurar títulos.
- [ ] Configurar legendas.
- [ ] Configurar eixos.
- [ ] Configurar filtros.
- [ ] Criar indicadores visuais.
- [ ] Validar gráficos.
- [ ] Documentar visualizações.
- [ ] Realizar commit.

### Fase 10 — Modelo de linguagem

- [ ] Estudar o funcionamento de LLMs.
- [ ] Selecionar modelo de linguagem.
- [ ] Consultar documentação da API.
- [ ] Verificar custos e limites.
- [ ] Criar chave de API.
- [ ] Configurar variável de ambiente.
- [ ] Criar config.py.
- [ ] Carregar credenciais.
- [ ] Importar integração do LangChain.
- [ ] Instanciar modelo.
- [ ] Configurar parâmetros.
- [ ] Realizar primeira pergunta.
- [ ] Receber resposta.
- [ ] Tratar erros da API.
- [ ] Documentar integração.
- [ ] Realizar commit.

### Fase 11 — Desenvolvimento do agente

- [ ] Criar agent.py.
- [ ] Criar tools.py.
- [ ] Criar validation.py.
- [ ] Criar prompt do sistema.
- [ ] Definir papel do agente.
- [ ] Definir limitações do agente.
- [ ] Criar ferramenta de leitura de tabelas.
- [ ] Criar ferramenta de consulta SQL.
- [ ] Criar ferramenta de estatísticas.
- [ ] Criar ferramenta de indicadores.
- [ ] Criar ferramenta de gráficos.
- [ ] Registrar ferramentas no agente.
- [ ] Implementar interpretação das perguntas.
- [ ] Implementar geração de SQL.
- [ ] Validar consultas SQL.
- [ ] Executar consultas autorizadas.
- [ ] Interpretar resultados.
- [ ] Gerar respostas contextualizadas.
- [ ] Implementar histórico de conversa.
- [ ] Validar respostas.
- [ ] Documentar agente.
- [ ] Realizar commit.

### Fase 12 — Interface web

- [ ] Configurar app.py.
- [ ] Importar Streamlit.
- [ ] Configurar título da aplicação.
- [ ] Criar menu lateral.
- [ ] Criar componente de upload.
- [ ] Validar arquivo recebido.
- [ ] Exibir DataFrame.
- [ ] Exibir resumo dos dados.
- [ ] Criar filtros.
- [ ] Exibir indicadores.
- [ ] Exibir gráficos.
- [ ] Criar campo de perguntas.
- [ ] Integrar interface com agente.
- [ ] Exibir respostas.
- [ ] Exibir histórico.
- [ ] Implementar mensagens de erro.
- [ ] Implementar exportação.
- [ ] Testar interface.
- [ ] Documentar interface.
- [ ] Realizar commit.

### Fase 13 — Testes e qualidade

- [ ] Configurar Pytest.
- [ ] Criar dados fictícios de teste.
- [ ] Testar importação CSV.
- [ ] Testar importação Excel.
- [ ] Testar tratamento de dados.
- [ ] Testar valores ausentes.
- [ ] Testar registros duplicados.
- [ ] Testar conexão SQLite.
- [ ] Testar consultas SQL.
- [ ] Testar cálculos.
- [ ] Testar validação de consultas.
- [ ] Testar ferramentas do agente.
- [ ] Testar respostas com dados conhecidos.
- [ ] Testar tratamento de erros.
- [ ] Executar testes automatizados.
- [ ] Verificar código com Ruff.
- [ ] Corrigir falhas.
- [ ] Documentar testes.
- [ ] Realizar commit.

### Fase 14 — Docker

- [ ] Estudar conceitos de imagens Docker.
- [ ] Estudar conceitos de contêineres.
- [ ] Verificar funcionamento do Docker.
- [ ] Criar Dockerfile.
- [ ] Definir imagem base.
- [ ] Definir diretório de trabalho.
- [ ] Copiar requirements.txt.
- [ ] Instalar dependências.
- [ ] Configurar usuário sem privilégios.
- [ ] Copiar código da aplicação.
- [ ] Definir porta 8501.
- [ ] Definir comando de inicialização.
- [ ] Criar .dockerignore.
- [ ] Construir imagem Docker.
- [ ] Listar imagens.
- [ ] Executar contêiner.
- [ ] Verificar contêiner em execução.
- [ ] Consultar logs.
- [ ] Acessar interface.
- [ ] Testar upload de arquivos.
- [ ] Testar conexão com banco.
- [ ] Testar agente de IA.
- [ ] Parar contêiner.
- [ ] Reiniciar contêiner.
- [ ] Documentar Docker.
- [ ] Realizar commit.

### Fase 15 — Docker Compose

- [ ] Criar compose.yaml.
- [ ] Configurar serviço.
- [ ] Configurar build.
- [ ] Configurar portas.
- [ ] Configurar variáveis de ambiente.
- [ ] Configurar volumes.
- [ ] Configurar política de reinicialização.
- [ ] Validar configuração.
- [ ] Executar Docker Compose.
- [ ] Verificar serviços.
- [ ] Testar persistência dos dados.
- [ ] Recriar contêiner.
- [ ] Validar aplicação.
- [ ] Documentar Docker Compose.
- [ ] Realizar commit.

### Fase 16 — Integração contínua

- [ ] Criar diretório .github/workflows.
- [ ] Criar arquivo ci.yml.
- [ ] Configurar eventos de execução.
- [ ] Configurar ambiente Python.
- [ ] Instalar dependências.
- [ ] Executar Ruff.
- [ ] Executar testes automatizados.
- [ ] Automatizar build Docker.
- [ ] Validar inicialização do contêiner.
- [ ] Verificar resultados.
- [ ] Corrigir falhas.
- [ ] Documentar pipeline.
- [ ] Realizar commit.

### Fase 17 — Publicação e entrega

- [ ] Revisar código-fonte.
- [ ] Revisar segurança.
- [ ] Revisar documentação.
- [ ] Revisar dependências.
- [ ] Criar exemplos de utilização.
- [ ] Adicionar capturas de tela.
- [ ] Criar CHANGELOG.md.
- [ ] Escolher licença.
- [ ] Criar primeira versão estável.
- [ ] Criar tag Git.
- [ ] Criar release no GitHub.
- [ ] Avaliar publicação da imagem Docker.
- [ ] Validar instalação em ambiente limpo.
- [ ] Finalizar documentação.
- [ ] Publicar projeto no portfólio.

---

## 19. Versionamento

O projeto utilizará Git e GitHub para controle de versão.

### 19.1 Padrão de commits

Será utilizado o padrão Conventional Commits.

| Prefixo | Finalidade |
|---|---|
| feat | Nova funcionalidade |
| fix | Correção de erro |
| docs | Documentação |
| style | Formatação |
| refactor | Refatoração |
| test | Testes |
| chore | Manutenção |
| build | Dependências e construção |
| ci | Integração contínua |
| perf | Melhoria de desempenho |

### 19.2 Exemplos de commits

```bash
git commit -m "docs: adiciona documentação inicial"
```

```bash
git commit -m "feat: implementa importação de arquivos csv"
```

```bash
git commit -m "feat: adiciona conexão com sqlite"
```

```bash
git commit -m "feat: implementa agente com langchain"
```

```bash
git commit -m "build: adiciona dockerfile da aplicação"
```

```bash
git commit -m "test: adiciona testes de tratamento de dados"
```

### 19.3 Fluxo de versionamento

```bash
git status
```

```bash
git add README.md
```

```bash
git diff --staged
```

```bash
git commit -m "docs: atualiza documentação"
```

```bash
git push
```

### 19.4 Estratégia de versões

O projeto seguirá o conceito de versionamento semântico.

| Versão planejada | Entrega |
|---|---|
| v0.1.0 | Ambiente e estrutura inicial |
| v0.2.0 | Importação de dados |
| v0.3.0 | Tratamento de dados |
| v0.4.0 | Banco SQLite |
| v0.5.0 | Análise e indicadores |
| v0.6.0 | Visualizações |
| v0.7.0 | Integração com LLM |
| v0.8.0 | Agente inteligente |
| v0.9.0 | Interface web e Docker |
| v1.0.0 | Primeira versão estável |

---

## 20. Documentação Técnica

A documentação detalhada será organizada no diretório docs.

| Documento planejado | Conteúdo |
|---|---|
| 01-ambiente.md | Configuração do ambiente |
| 02-arquitetura.md | Arquitetura do sistema |
| 03-ingestao.md | Importação de arquivos |
| 04-tratamento.md | Limpeza e transformação |
| 05-banco-de-dados.md | Modelagem e SQL |
| 06-analise.md | Indicadores e estatísticas |
| 07-agente-ia.md | LangChain e modelo de linguagem |
| 08-interface.md | Desenvolvimento com Streamlit |
| 09-docker.md | Imagens e contêineres |
| 10-testes.md | Estratégia de testes |
| 11-deploy.md | Publicação da aplicação |

Cada documento técnico deverá conter:

- Objetivo da etapa.
- Conceitos utilizados.
- Tecnologias utilizadas.
- Comandos executados.
- Explicação dos comandos.
- Código implementado.
- Resultados obtidos.
- Erros encontrados.
- Soluções aplicadas.
- Referências consultadas.

---

## 21. Referências Oficiais

### Python

- [Python](https://docs.python.org/pt-br/3/)
- [Ambientes virtuais](https://docs.python.org/pt-br/3/library/venv.html)
- [Pip](https://pip.pypa.io/en/stable/)
- [PEP 8](https://peps.python.org/pep-0008/)

### Engenharia de dados

- [Pandas](https://pandas.pydata.org/docs/)
- [NumPy](https://numpy.org/doc/)
- [OpenPyXL](https://openpyxl.readthedocs.io/)
- [SQLite](https://www.sqlite.org/docs.html)
- [SQLite com Python](https://docs.python.org/pt-br/3/library/sqlite3.html)
- [SQLAlchemy](https://docs.sqlalchemy.org/)

### Inteligência Artificial

- [LangChain](https://docs.langchain.com/)
- [Google Gemini](https://ai.google.dev/gemini-api/docs)
- [Google AI Studio](https://aistudio.google.com/)
- [OpenAI](https://platform.openai.com/docs/)
- [Pydantic](https://docs.pydantic.dev/)

### Visualização

- [Streamlit](https://docs.streamlit.io/)
- [Plotly](https://plotly.com/python/)
- [Jupyter](https://docs.jupyter.org/)

### DevOps

- [Git](https://git-scm.com/doc)
- [GitHub](https://docs.github.com/pt)
- [GitHub Codespaces](https://docs.github.com/pt/codespaces)
- [GitHub Actions](https://docs.github.com/pt/actions)
- [Dev Containers](https://containers.dev/)
- [Docker](https://docs.docker.com/)
- [Dockerfile](https://docs.docker.com/reference/dockerfile/)
- [Docker Compose](https://docs.docker.com/compose/)
- [Docker Volumes](https://docs.docker.com/engine/storage/volumes/)

### Testes e qualidade

- [Pytest](https://docs.pytest.org/)
- [Ruff](https://docs.astral.sh/ruff/)

### Documentação e padrões

- [Markdown GitHub](https://docs.github.com/pt/get-started/writing-on-github)
- [Mermaid](https://mermaid.js.org/)
- [Conventional Commits](https://www.conventionalcommits.org/pt-br/v1.0.0/)
- [Semantic Versioning](https://semver.org/lang/pt-BR/)
- [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/)
- [Diátaxis](https://diataxis.fr/)

---

## 22. Melhorias Futuras

Após a conclusão da primeira versão, poderão ser
implementadas novas funcionalidades.

- Integração com PostgreSQL.
- Integração com MySQL.
- Integração com SQL Server.
- Integração com APIs externas.
- Suporte a múltiplos arquivos.
- Relacionamento entre tabelas.
- Implementação de autenticação.
- Controle de acesso por usuário.
- Histórico persistente de conversas.
- Integração com modelos locais via Ollama.
- Implementação de RAG.
- Integração com LangGraph.
- Desenvolvimento de API com FastAPI.
- Geração de relatórios PDF.
- Exportação de relatórios Excel.
- Dashboards personalizados.
- Análise preditiva.
- Integração com serviços em nuvem.
- Monitoramento da aplicação.
- Monitoramento de custos dos modelos de IA.
- Publicação de imagens Docker em um registro.

---

## 23. Autor

**Nome:** [Frederico Rocha]

**GitHub:** [(https://github.com/Fridrock21)

**LinkedIn:** [Seu perfil](https://www.linkedin.com/in/Fred-brasiL)

### Áreas de estudo

- Engenharia de Dados.
- Análise de Dados.
- Ciência de Dados.
- Inteligência Artificial.
- Engenharia de Software.
- DevOps.
- Computação em Nuvem.

---

## 📌 Status do Projeto

🚧 Em planejamento e desenvolvimento.

### Progresso

- [x] Criação do repositório.
- [ ] Documentação inicial.
- [ ] Configuração do ambiente.
- [ ] Engenharia de dados.
- [ ] Banco de dados.
- [ ] Análise de dados.
- [ ] Inteligência Artificial.
- [ ] Interface web.
- [ ] Testes automatizados.
- [ ] Docker.
- [ ] Integração contínua.
- [ ] Publicação.

---

## 📄 Licença

Licença a definir antes da distribuição do projeto.

---

Projeto desenvolvido para fins de aprendizado,
desenvolvimento profissional e construção de portfólio
nas áreas de Dados, Inteligência Artificial e DevOps.
