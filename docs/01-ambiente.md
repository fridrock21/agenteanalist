# 01 - Configuração do Ambiente de Desenvolvimento

## 1. Objetivo

Preparar o ambiente de desenvolvimento do projeto
AI Data Analyst utilizando GitHub Codespaces, Linux,
Python, Git e Docker.

## 2. Identificação do projeto

| Propriedade | Informação |
|---|---|
| Projeto | AI Data Analyst |
| Repositório | agenteanalist |
| Usuário GitHub | fridrock21 |
| Branch | main |
| Ambiente | GitHub Codespaces |
| Editor | VS Code |
| Diretório | /workspaces/agenteanalist |

## 3. Infraestrutura

| Recurso | Especificação |
|---|---|
| Sistema operacional | Ubuntu 24.04.5 LTS |
| Arquitetura | x86_64 |
| Processadores | 2 CPUs |
| Memória RAM | 7.756 GiB |
| Kernel | 6.8.0-1073-azure |

## 4. Tecnologias instaladas

| Tecnologia | Versão |
|---|---|
| Python padrão | 3.14.2 |
| Python do projeto | 3.12.3 |
| Pip do projeto | 26.3.1 |
| Git | 2.56.0 |
| Docker | 29.9.2-2 |
| Docker Compose | 5.6.1 |

## 5. Criação do GitHub Codespaces

Procedimentos realizados:

1. Acesso ao repositório GitHub.
2. Seleção do botão Code.
3. Acesso à aba Codespaces.
4. Criação do ambiente na branch main.
5. Inicialização do VS Code online.
6. Abertura do terminal Linux.

## 6. Verificação do ambiente Linux

### 6.1 Identificação do sistema operacional

```bash
cat /etc/os-release
```

Objetivo: identificar a distribuição e versão do Linux.

Resultado: Ubuntu 24.04.5 LTS.

### 6.2 Identificação do diretório atual

```bash
pwd
```

Resultado:

```text
/workspaces/agenteanalist
```

### 6.3 Listagem de arquivos

```bash
ls -la
```

Objetivo: visualizar arquivos, diretórios ocultos
e permissões do sistema.

## 7. Verificação das ferramentas

### 7.1 Python padrão

```bash
python --version
```

Versão identificada antes da ativação do ambiente
virtual: Python 3.14.2.

### 7.2 Python do projeto

```bash
python3.12 --version
```

Versão identificada: Python 3.12.3.

Foi escolhido o Python 3.12 para manter a compatibilidade
com a imagem Docker planejada para a aplicação.

### 7.3 Gerenciador de pacotes

```bash
python -m pip --version
```

O Pip é responsável pelo gerenciamento das bibliotecas
e dependências Python.

### 7.4 Git

```bash
git --version
```

Versão identificada: 2.56.0.

### 7.5 Verificação do repositório

```bash
git status
```

Branch identificada: main.

### 7.6 Docker

```bash
docker --version
```

Versão identificada: 29.9.2-2.

### 7.7 Docker Compose

```bash
docker compose version
```

Versão identificada: 5.6.1.

### 7.8 Docker Engine

```bash
docker info
```

A comunicação com o Docker Engine foi validada.

Resultados iniciais:

- Contêineres: 0.
- Imagens: 0.
- Storage Driver: overlayfs.
- Arquitetura: x86_64.
- Docker Engine: ativo.

## 8. Configuração do ambiente virtual

### 8.1 Conceito

O ambiente virtual Python permite isolar as dependências
do projeto, facilitando o gerenciamento de bibliotecas
e reduzindo conflitos entre versões.

### 8.2 Instalação da dependência Venv

Durante a configuração foi identificada a necessidade
do pacote python3.12-venv.

Comandos de instalação no Ubuntu:

```bash
sudo apt update
sudo apt install python3.12-venv -y
```

### 8.3 Criação do ambiente virtual

```bash
python3.12 -m venv .venv
```

| Parâmetro | Descrição |
|---|---|
| python3.12 | Interpretador selecionado |
| -m | Execução de módulo |
| venv | Módulo de ambiente virtual |
| .venv | Diretório do ambiente |

### 8.4 Ativação do ambiente

```bash
source .venv/bin/activate
```

### 8.5 Validação do interpretador

```bash
which python
```

Resultado obtido:

```text
/workspaces/agenteanalist/.venv/bin/python
```

### 8.6 Validação da versão

```bash
python --version
```

Resultado obtido:

```text
Python 3.12.3
```

### 8.7 Atualização do Pip

```bash
python -m pip install --upgrade pip
```

| Estado | Versão |
|---|---|
| Anterior | 24.0 |
| Atual | 26.3.1 |

### 8.8 Verificação das bibliotecas

```bash
python -m pip list
```

Bibliotecas instaladas nesta etapa:

| Pacote | Versão |
|---|---|
| pip | 26.3.1 |

### 8.9 Desativação do ambiente

Quando necessário, utilizar:

```bash
deactivate
```

### 8.10 Reativação do ambiente

Ao iniciar uma nova sessão de terminal, caso o ambiente
não esteja ativo, executar:

```bash
source .venv/bin/activate
```

## 9. Configuração do Gitignore

### 9.1 Objetivo

Evitar o versionamento de arquivos temporários,
credenciais, ambientes virtuais e dados locais.

### 9.2 Criação do arquivo

```bash
touch .gitignore
```

### 9.3 Configuração

```gitignore
# Ambiente virtual Python
.venv/
venv/

# Arquivos temporários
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

# Qualidade de código
.ruff_cache/

# Logs
*.log

# Sistema operacional
.DS_Store
```

### 9.4 Validação

```bash
git check-ignore -v .venv/
```

Resultado obtido:

```text
.gitignore:2:.venv/    .venv/
```

A validação confirmou que o ambiente virtual está
sendo ignorado pelo Git.

## 10. Estrutura inicial do projeto

```text
agenteanalist/
├── .git/
├── .venv/
├── docs/
│   └── 01-ambiente.md
├── .gitignore
└── README.md
```

### Responsabilidade dos arquivos

| Arquivo ou diretório | Finalidade |
|---|---|
| .git | Controle de versão |
| .venv | Ambiente virtual Python |
| docs | Documentação técnica |
| .gitignore | Regras de exclusão do Git |
| README.md | Documentação principal |

## 11. Troubleshooting

Registro dos problemas encontrados durante a
configuração do ambiente.

### Problema 01 - Dependência Venv ausente

**Descrição**

Falha na criação do ambiente virtual Python 3.12.

**Causa**

Ausência da dependência necessária para criação
do ambiente virtual com Pip.

**Solução**

```bash
sudo apt update
sudo apt install python3.12-venv -y
python3.12 -m venv .venv
```

**Status:** Resolvido.

### Problema 02 - Diretório criado incorretamente

**Descrição**

Criação acidental do diretório .venv] devido à
digitação de um colchete adicional.

**Solução**

O diretório incorreto foi movido para uma pasta
temporária, preservando o ambiente virtual correto.

```bash
mv -n -- '.venv]' /tmp/agenteanalist-venv-duplicada
```

**Status:** Resolvido.

### Problema 03 - Falha na ativação do ambiente

**Mensagem**

```text
bash: .venv/bin/activate: No such file or directory
```

**Causa**

Ambiente virtual incompleto e diretório criado
com nome incorreto.

**Solução**

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

**Status:** Resolvido.

### Problema 04 - Execução incorreta de comandos

**Descrição**

Execução de resultados esperados e representações
visuais diretamente no terminal.

**Aprendizado**

O terminal Bash interpreta cada linha como uma
instrução executável.

É necessário distinguir comandos, resultados,
documentação e representações visuais.

**Status:** Identificado e compreendido.

## 12. Conceitos aprendidos

- GitHub Codespaces.
- Terminal Bash.
- Sistema operacional Linux.
- Estrutura de diretórios.
- Arquivos ocultos.
- Interpretador Python.
- Ambiente virtual.
- Gerenciamento de dependências.
- Gerenciador de pacotes APT.
- Gerenciador de pacotes Pip.
- Controle de versão Git.
- Configuração do Gitignore.
- Docker Engine.
- Docker Compose.
- Resolução de problemas.
- Documentação Markdown.

## 13. Checklist de validação

- [x] Criar GitHub Codespaces.
- [x] Verificar sistema operacional.
- [x] Verificar recursos computacionais.
- [x] Verificar Python.
- [x] Verificar Git.
- [x] Verificar Docker.
- [x] Verificar Docker Compose.
- [x] Validar Docker Engine.
- [x] Criar ambiente virtual.
- [x] Ativar ambiente virtual.
- [x] Validar interpretador Python.
- [x] Atualizar Pip.
- [x] Criar Gitignore.
- [x] Validar Gitignore.
- [x] Criar diretório de documentação.
- [ ] Configurar interpretador do VS Code.
- [ ] Atualizar README.
- [ ] Realizar commit.
- [ ] Realizar push.

## 14. Referências oficiais

- [Python](https://docs.python.org/pt-br/3/)
- [Venv](https://docs.python.org/pt-br/3/library/venv.html)
- [Pip](https://pip.pypa.io/)
- [Ubuntu](https://ubuntu.com/)
- [Git](https://git-scm.com/doc)
- [Gitignore](https://git-scm.com/docs/gitignore)
- [GitHub Codespaces](https://docs.github.com/pt/codespaces)
- [Docker](https://docs.docker.com/)
- [Docker Compose](https://docs.docker.com/compose/)

---

Projeto: AI Data Analyst

Autor: fridrock21

Etapa: Configuração do ambiente de desenvolvimento.