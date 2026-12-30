"""
Dashboard de Filmes e Séries — Streamlit
Ana Catharina (cath-coder) — Bacharelado em IA, PIT

Para rodar:
    pip install -r requirements.txt
    streamlit run app.py
"""

import streamlit as st
import pandas as pd

st.set_page_config(page_title="Filmes e Séries 🎬", page_icon="🎬", layout="wide")

st.title("🎬 Dashboard de Filmes e Séries")
st.write("Análise de filmes e séries com Python, pandas e Streamlit.")

# Ler os dados
df = pd.read_csv("dados.csv")

# Filtros na lateral
st.sidebar.header("Filtros")
tipos = st.sidebar.multiselect("Tipo", df["tipo"].unique(), default=list(df["tipo"].unique()))
generos = st.sidebar.multiselect("Gênero", sorted(df["genero"].unique()), default=sorted(df["genero"].unique()))
plataformas = st.sidebar.multiselect("Plataforma", sorted(df["plataforma"].unique()), default=sorted(df["plataforma"].unique()))
nota_minima = st.sidebar.slider("Nota mínima", 0.0, 10.0, 0.0, 0.1)

df_filtrado = df[
    (df["tipo"].isin(tipos))
    & (df["genero"].isin(generos))
    & (df["plataforma"].isin(plataformas))
    & (df["nota"] >= nota_minima)
]

# Métricas no topo
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total de títulos", len(df_filtrado))
col2.metric("Nota média", f"{df_filtrado['nota'].mean():.2f}" if len(df_filtrado) else "—")
col3.metric("Filmes", int((df_filtrado["tipo"] == "Filme").sum()))
col4.metric("Séries", int((df_filtrado["tipo"] == "Série").sum()))

# Melhor avaliado
if len(df_filtrado):
    melhor = df_filtrado.sort_values("nota", ascending=False).iloc[0]
    st.success(f"🏆 Melhor avaliado: **{melhor['titulo']}** ({melhor['tipo']}) — nota {melhor['nota']}")

# Gráficos lado a lado
col_g1, col_g2 = st.columns(2)

with col_g1:
    st.subheader("Nota média por gênero")
    media_genero = df_filtrado.groupby("genero")["nota"].mean().sort_values()
    st.bar_chart(media_genero, color="#ec5f8f")

with col_g2:
    st.subheader("Quantidade por plataforma")
    st.bar_chart(df_filtrado["plataforma"].value_counts(), color="#b08a2e")

# Tabela
st.subheader("📋 Títulos")
st.dataframe(df_filtrado.sort_values("nota", ascending=False), use_container_width=True)

# Recomendador
st.subheader("🤖 Recomendador")
st.write("Escolha um título que você gostou e veja outros parecidos, do mesmo gênero e com nota alta.")

titulo_escolhido = st.selectbox("Um título que você gostou:", sorted(df["titulo"].unique()))

if titulo_escolhido:
    escolhido = df[df["titulo"] == titulo_escolhido].iloc[0]
    parecidos = df[
        (df["genero"] == escolhido["genero"])
        & (df["titulo"] != titulo_escolhido)
    ].sort_values("nota", ascending=False).head(3)

    st.write(f"Você gostou de **{escolhido['titulo']}** ({escolhido['genero']}, nota {escolhido['nota']}). Que tal:")
    for _, linha in parecidos.iterrows():
        st.write(f"- **{linha['titulo']}** ({linha['tipo']}) — {linha['genero']}, nota {linha['nota']}, {linha['plataforma']}")
