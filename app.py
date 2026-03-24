import streamlit as st
import pandas as pd
import random

st.title("Qual filme assistir hoje?")
st.write("Escolha seu próximo filme em poucos cliques!")
st.write("Aluno: Erick")

df = pd.read_csv('movies_metadata.csv', low_memory=False)
df = df[['title', 'genres', 'release_date', 'runtime', 'vote_average', 'popularity']].dropna()

def arrumar_genero(texto):
    try:
        return eval(texto)[0]['name']
    except:
        return "Sem Genero"

df['genero'] = df['genres'].apply(arrumar_genero)
df['ano'] = df['release_date'].str[:4].astype(int)
df['runtime'] = pd.to_numeric(df['runtime'], errors='coerce')
df['vote_average'] = pd.to_numeric(df['vote_average'], errors='coerce')
df = df[df['runtime'] > 0]

st.sidebar.title("Filtros")

lista_generos = df['genero'].unique().tolist()
filtro_genero = st.sidebar.selectbox("Gênero", lista_generos)
filtro_nota = st.sidebar.slider("Nota mínima", 0.0, 10.0, 5.0)
filtro_duracao = st.sidebar.slider("Duração máxima", 50, 250, 120)
filtro_ano = st.sidebar.slider("Ano", 1950, 2020, (1990, 2010))

df_final = df[
    (df['genero'] == filtro_genero) & 
    (df['vote_average'] >= filtro_nota) & 
    (df['runtime'] <= filtro_duracao) & 
    (df['ano'] >= filtro_ano[0]) & 
    (df['ano'] <= filtro_ano[1])
]

if st.button("Me Surpreenda"):
    if len(df_final) > 0:
        sorteio = df_final.sample(1)
        st.success("Filme sorteado: " + sorteio['title'].values[0])
    else:
        st.error("Nenhum filme pra sortear")

st.write("Lista de filmes:")
st.dataframe(df_final[['title', 'ano', 'vote_average', 'runtime', 'genero']])

st.write("Graficos")

st.write("Notas dos filmes")
st.bar_chart(df_final['vote_average'].value_counts())

st.write("Quantidade por genero")
st.bar_chart(df_final['genero'].value_counts())

st.write("Filmes por ano")
st.line_chart(df_final['ano'].value_counts())