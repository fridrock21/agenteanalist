# 02 - Arquitetura e Estrutura do Projeto

## 1. Objetivo

Organizar a estrutura de diretórios e módulos Python
do projeto AI Data Analyst, aplicando boas práticas
de desenvolvimento e separação de responsabilidades.

## 2. Arquitetura modular

O projeto utiliza uma arquitetura modular, permitindo
que cada componente possua uma responsabilidade específica.

Benefícios:

- Organização do código.
- Facililidade de manutenção.
- Reutilização de funções.
- Facilidade de testes.
- Expansão das funcionalidades.
- Redução do acoplamento entre componentes.

## 3. Estrutura de diretórios

```text
agenteanalist/
├── data/
│   ├── raw/
│   ├── processed/
│   └── samples/
├── database/
├── docs/
│   ├── 01-ambiente.md
│   └── 02-arquitetura.md
├── notebooks/
├── prompts/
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
├── tests/
├── .env.example
├── .gitignore
├── app.py
└── README.md
```

## 4. Criação dos diretórios

```bash
mkdir -p src
mkdir -p data/raw
mkdir -p data/processed
mkdir -p data/samples
mkdir -p database
mkdir -p notebooks
mkdir -p prompts
mkdir -p tests
```

## 5. Responsabilidade dos diretórios

| Diretório | Responsabilidade |
|---|---|
| src | Código-fonte Python |
| data/raw | Dados originais |
| data/processed | Dados tratados |
| data/samples | Dados fictícios |
| database | Banco SQLite |
| notebooks | Análises exploratórias |
| prompts | Instruções do agente |
| tests | Testes automatizados |
| docs | Documentação técnica |

Os diretórios data/raw e data/processed são locais
e estão protegidos pelo .gitignore.

## 6. Versionamento de diretórios vazios

O Git não registra diretórios vazios.

Para preservar determinados diretórios no repositório,
foi utilizada a convenção .gitkeep.

```bash
touch data/samples/.gitkeep
touch database/.gitkeep
touch notebooks/.gitkeep
touch prompts/.gitkeep
touch tests/.gitkeep
```

## 7. Módulos Python

| Módulo | Responsabilidade | Status |
|---|---|---|
| __init__.py | Inicialização do pacote | Criado |
| config.py | Configurações | Implementação inicial |
| ingestion.py | Importação | Criado |
| cleaning.py | Tratamento | Criado |
| database.py | Banco de dados | Criado |
| analytics.py | Análises | Criado |
| visualization.py | Gráficos | Criado |
| validation.py | Validações | Criado |
| tools.py | Ferramentas | Criado |
| agent.py | Agente de IA | Criado |
| app.py | Programa principal | Implementação inicial |

## 8. Configuração centralizada

Arquivo responsável: src/config.py.

Foi utilizada a biblioteca pathlib para manipulação
dos caminhos de arquivos e diretórios.

Configurações implementadas:

- PROJECT_NAME
- VERSION
- AUTHOR
- BASE_DIR
- DATA_DIR
- RAW_DIR
- PROCESSED_DIR
- SAMPLES_DIR
- DATABASE_DIR
- DATABASE_PATH

A utilização de caminhos dinâmicos facilita a execução
em diferentes ambientes, incluindo contêineres Docker.

## 9. Programa principal

O arquivo app.py representa o ponto de entrada
da aplicação.

Responsabilidades atuais:

- Importar configurações.
- Executar a função principal.
- Exibir informações do projeto.
- Apresentar caminhos dos diretórios.

## 10. Fluxo de execução

```mermaid
flowchart TD
    A[Terminal] --> B[app.py]
    B --> C[src/config.py]
    C --> D[Configurações]
    D --> E[Função main]
    E --> F[Exibição dos resultados]
```

## 11. Execução do programa

Comando utilizado:

```bash
python app.py
```

Resultado obtido:

```text
==================================================
Projeto: AI Data Analyst
Versão: 0.1.0
Autor: fridrock21
==================================================
Configurações do ambiente:
Diretório principal: /workspaces/agenteanalist
Diretório de dados: /workspaces/agenteanalist/data
Banco de dados: /workspaces/agenteanalist/database/analytics.db
==================================================
Configurações carregadas com sucesso!
```

O teste confirmou o funcionamento da importação
dos módulos e a resolução dos caminhos.

A criação do banco SQLite será implementada em
uma etapa posterior.

## 12. Conceitos aprendidos

- Arquitetura modular.
- Separação de responsabilidades.
- Pacotes Python.
- Módulos Python.
- Importação de módulos.
- Funções.
- Constantes.
- F-strings.
- Biblioteca pathlib.
- Caminhos absolutos e relativos.
- Diretórios Linux.
- Versionamento de arquivos.
- Convenção .gitkeep.
- Ponto de entrada de uma aplicação.

## 13. Comandos utilizados

| Comando | Finalidade |
|---|---|
| mkdir -p | Criar diretórios |
| touch | Criar arquivos |
| ls -la | Listar arquivos |
| find | Localizar arquivos |
| python app.py | Executar aplicação |
| git status | Verificar alterações |

## 14. Checklist

- [x] Criar diretórios.
- [x] Criar módulos Python.
- [x] Criar arquivos .gitkeep.
- [x] Criar arquivo .env.example.
- [x] Implementar configurações iniciais.
- [x] Implementar programa principal.
- [x] Executar primeiro programa.
- [x] Validar importação de módulos.
- [x] Documentar arquitetura.
- [ ] Instalar dependências externas.

## 15. Referências oficiais

- [Python](https://docs.python.org/pt-br/3/)
- [Módulos Python](https://docs.python.org/pt-br/3/tutorial/modules.html)
- [Pathlib](https://docs.python.org/pt-br/3/library/pathlib.html)
- [Funções Python](https://docs.python.org/pt-br/3/tutorial/controlflow.html)
- [Git](https://git-scm.com/doc)
- [PEP 8](https://peps.python.org/pep-0008/)

---

Projeto: AI Data Analyst

Autor: fridrock21

Versão: 0.1.0

Fase: 03 - Estrutura do projeto