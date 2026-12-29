# 08 - Interface Web com Streamlit

## 1. Objetivo

Desenvolver uma interface web interativa para apresentação
de indicadores, gráficos e tabelas utilizando Python.

## 2. Tecnologias utilizadas

| Tecnologia | Versão | Finalidade |
|---|---|---|
| Python | 3.12.3 | Desenvolvimento |
| Pandas | 3.1.2 | Manipulação de dados |
| Plotly | 7.3.0 | Gráficos interativos |
| Streamlit | 1.69.0 | Interface web |

## 3. Arquivo desenvolvido

dashboard_demo.py

## 4. Instalação

```bash
python -m pip install pandas plotly streamlit
```

## 5. Execução

```bash
python -m streamlit run dashboard_demo.py
```

Porta utilizada: 8501.

## 6. Arquitetura da interface

```mermaid
flowchart TD
    A[Usuário] --> B[Streamlit]
    B --> C[Filtros]
    C --> D[Pandas]
    D --> E[Indicadores]
    D --> F[Plotly]
    D --> G[Tabela]
    D --> H[Exportação CSV]
```

## 7. Funcionalidades implementadas

- [x] Interface web.
- [x] Menu lateral.
- [x] Filtro de produtos.
- [x] Criação de DataFrame.
- [x] Cálculo de faturamento.
- [x] Indicadores de desempenho.
- [x] Gráfico de barras.
- [x] Gráfico de rosca.
- [x] Tabela interativa.
- [x] Exportação CSV.
- [x] Tratamento de seleção vazia.

## 8. Dados fictícios utilizados

| Produto | Quantidade | Preço unitário | Faturamento |
|---|---:|---:|---:|
| Notebook | 10 | 3000 | 30000 |
| Mouse | 50 | 80 | 4000 |
| Teclado | 30 | 150 | 4500 |
| Monitor | 15 | 1200 | 18000 |
| Headset | 20 | 250 | 5000 |

## 9. Indicadores

| Indicador | Resultado |
|---|---:|
| Faturamento total | R$ 61.500,00 |
| Unidades vendidas | 125 |
| Faturamento médio por produto | R$ 12.300,00 |

## 10. Regras de cálculo

### Faturamento

Faturamento = Quantidade × Preço unitário

### Faturamento total

Soma do faturamento dos produtos selecionados.

### Faturamento médio por produto

Faturamento total dividido pela quantidade
de produtos selecionados.

## 11. Testes funcionais

| ID | Teste | Resultado |
|---|---|---|
| TF01 | Inicialização da interface | Aprovado |
| TF02 | Exibição dos indicadores | Aprovado |
| TF03 | Exibição dos gráficos | Aprovado |
| TF04 | Filtragem de produtos | Aprovado |
| TF05 | Atualização dos indicadores | Aprovado |
| TF06 | Seleção vazia | Aprovado |
| TF07 | Exportação CSV | Aprovado |

## 12. Encerramento da aplicação

Para interromper o servidor Streamlit, utilizar
Ctrl + C no terminal.

## 13. Conceitos aprendidos

- Desenvolvimento web com Python.
- Manipulação de DataFrames.
- Programação reativa com Streamlit.
- Visualização de dados.
- Indicadores de desempenho.
- Filtros interativos.
- Exportação de arquivos.
- Testes funcionais.
- Encaminhamento de portas no Codespaces.

## 14. Melhorias futuras

- [ ] Importação de arquivos CSV.
- [ ] Importação de arquivos Excel.
- [ ] Integração com SQLite.
- [ ] Integração com LangChain.
- [ ] Chat com inteligência artificial.
- [ ] Geração dinâmica de gráficos.
- [ ] Relatórios automatizados.
- [ ] Execução em Docker.

## 15. Referências

- [Streamlit](https://docs.streamlit.io/)
- [Plotly](https://plotly.com/python/)
- [Pandas](https://pandas.pydata.org/docs/)

---

Projeto: AI Data Analyst

Autor: fridrock21

Status: Dashboard demonstrativo implementado e testado.