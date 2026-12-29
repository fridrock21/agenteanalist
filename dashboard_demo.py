import streamlit as st
import pandas as pd
import plotly.express as px

# Configuração da página
st.set_page_config(
    page_title="AI Data Analyst",
    page_icon="📊",
    layout="wide"
)

# Título da aplicação
st.title("📊 AI Data Analyst")
st.subheader("Dashboard de Vendas")
st.caption("Projeto de análise de dados com Python")

# Dados fictícios
dados = {
    "Produto": [
        "Notebook",
        "Mouse",
        "Teclado",
        "Monitor",
        "Headset"
    ],
    "Quantidade": [10, 50, 30, 15, 20],
    "Preco": [3000, 80, 150, 1200, 250]
}

# Criar DataFrame
df = pd.DataFrame(dados)

# Calcular faturamento
df["Faturamento"] = df["Quantidade"] * df["Preco"]

# Filtro lateral
st.sidebar.header("Filtros")

produtos = st.sidebar.multiselect(
    "Selecione os produtos",
    options=df["Produto"].tolist(),
    default=df["Produto"].tolist()
)

# Filtrar dados
df_filtrado = df[df["Produto"].isin(produtos)]

# Formatação monetária
def moeda(valor):
    return f"R$ {valor:,.2f}".replace(
        ",", "X"
    ).replace(".", ",").replace("X", ".")

# Validar seleção
if df_filtrado.empty:
    st.warning("Selecione pelo menos um produto.")
    st.stop()

# Calcular indicadores
faturamento = df_filtrado["Faturamento"].sum()
quantidade = df_filtrado["Quantidade"].sum()
media = df_filtrado["Faturamento"].mean()

# Criar três colunas
col1, col2, col3 = st.columns(3)

# Exibir indicadores
col1.metric(
    "💰 Faturamento Total",
    moeda(faturamento)
)

col2.metric(
    "📦 Unidades Vendidas",
    int(quantidade)
)

col3.metric(
    "📈 Faturamento Médio por Produto",
    moeda(media)
)

st.divider()

# Criar gráfico de barras
grafico = px.bar(
    df_filtrado,
    x="Produto",
    y="Faturamento",
    color="Produto",
    title="Faturamento por Produto",
    text_auto=True
)

# Criar gráfico de pizza
pizza = px.pie(
    df_filtrado,
    names="Produto",
    values="Faturamento",
    title="Participação no Faturamento",
    hole=0.4
)

# Exibir gráficos
graf1, graf2 = st.columns(2)

with graf1:
    st.plotly_chart(grafico)

with graf2:
    st.plotly_chart(pizza)

# Exibir tabela
st.subheader("📋 Tabela de Vendas")

st.dataframe(
    df_filtrado,
    hide_index=True
)

# Botão de download CSV
csv = df_filtrado.to_csv(
    index=False,
    sep=";"
).encode("utf-8-sig")

st.download_button(
    label="📥 Baixar dados em CSV",
    data=csv,
    file_name="vendas.csv",
    mime="text/csv"
)

st.divider()

# Rodapé
st.caption("Desenvolvido por fridrock21 | Versão 0.1.0")