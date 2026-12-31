# Fase 05 — Importação de dados

## Objetivo
Ler arquivos locais em DataFrames com Pandas, inspecionar sua estrutura e rejeitar entradas inválidas sem alterar os dados originais. O módulo src/ingestion.py usa a configuração SAMPLES_DIR de src/config.py; OpenPyXL é o leitor de Excel.

## Executar demonstração
Na raiz do repositório, com o ambiente virtual ativo:

```bash
source .venv/bin/activate
python -m src.ingestion
python -m src.ingestion data/samples/vendas.csv
python -m src.ingestion data/raw/vendas.xlsx --sheet Vendas
python -m src.ingestion data/raw/vendas.csv --sep ';' --encoding latin-1
```

Os dois últimos comandos são exemplos para arquivos que o usuário deve fornecer. O primeiro usa a amostra fictícia de oito vendas e imprime cinco primeiras/últimas linhas, dimensões, nomes de colunas e tipos inferidos.

## API do módulo

```python
from src.ingestion import load_data, summarize_data, IngestionError

try:
    df = load_data("data/samples/vendas.csv")
    print(df.head())
    print(df.tail())
    print(summarize_data(df))
except IngestionError as exc:
    print(exc)
```

- validate_file: verifica existência, extensão e tamanho máximo de 10 MiB.
- load_data: aceita CSV (UTF-8 com BOM opcional, separador padrão vírgula) ou XLSX (primeira aba por padrão; uma aba por nome/índice). CSV permite separador explícito e encoding configurável; números decimais usam ponto.
- summarize_data: retorna contagens, nomes e tipos inferidos sem modificar o DataFrame.
- IngestionError: informa problemas de extensão, conteúdo, tamanho, caminho, codificação e leitura. O CLI retorna código 2 em caso de erro.
- A estrutura CSV é verificada antes da leitura e XLSX tem limite de 100 MiB descompactados. Arquivos vazios e sem registros são rejeitados. Esses limites ajudam a reduzir riscos, mas não garantem proteção completa contra arquivos hostis.

## Resultado e qualidade
A amostra possui 8 registros e 5 colunas: id, data, produto, quantidade e valor_unitario. O tipo da data permanece texto nesta fase; conversão, valores ausentes e duplicidades serão tratados na Fase 06.

```bash
python -m pytest -q tests/test_ingestion.py
python -m pytest -q tests
python -m ruff check app.py *_demo.py src tests
```

Resultados: 15 testes de ingestão aprovados; 28 testes totais aprovados; Ruff sem erros. Testes cobrem CSV, separadores, codificação, XLSX e seleção de aba, entradas malformadas, extensões, arquivos inexistentes, limites e preservação. Planilhas XLSX de teste são geradas em diretórios temporários, não publicadas.

## Escopo e limitações
Importação por caminho local; upload web pertence à Fase 12. Não oferece suporte a XLS legado, múltiplas abas simultâneas ou detecção automática de separador/codificação. Não há conversão de tipos explícita, limpeza, persistência no SQLite ou chamadas de IA nesta fase. Use dados fictícios no Git e dados reais em data/raw, ignorado pelo Git.
