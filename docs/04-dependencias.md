# Fase 04 — Dependências e integração com IA

Validação realizada em 31/12/2026 no GitHub Codespaces, Python 3.12 e ambiente virtual .venv.

## Reproduzir o ambiente

A instalação exige acesso ao repositório de pacotes Python. Crie e ative um ambiente virtual em um ambiente novo:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Para desenvolvimento e testes, instale também:

```bash
python -m pip install -r requirements-dev.txt
```

O requirements.txt registra 77 dependências do ambiente de execução. O requirements-dev.txt referencia esse arquivo e fixa as versões de 74 dependências adicionais, incluindo Pytest 9.2.0, Ruff 0.17.8 e Jupyter 1.1.1. As versões existentes foram preservadas na instalação com -c requirements.txt.

## Integração com IA

Os protótipos analista_demo.py e gemini_demo.py usam a integração LangChain/Gemini. O prompt em prompts/analyst.md prevê respostas estruturadas, distinção entre fatos e hipóteses e indicação de limitações. Para executar os exemplos com Gemini, configure GOOGLE_API_KEY no arquivo local .env a partir de .env.example; nunca publique o arquivo .env ou chaves reais. Não houve chamada ao Gemini durante esta validação.

## Verificação local

```bash
python -m pip check
python -m ruff check app.py *_demo.py src tests
python -m pytest -q tests/test_environment.py
```

Resultados: 13 testes aprovados (11 importações, integração Pandas/SQLite em memória e regras do prompt); Ruff aprovado após organizar cinco blocos de importação; pip check sem conflitos; os dois arquivos de dependências, combinados, coincidem com pip freeze. Não foi feita uma reinstalação em ambiente limpo nem uma nova chamada à API. O agente completo e seus testes funcionais serão desenvolvidos nas próximas fases.

Próxima fase: importação de dados CSV/Excel.
