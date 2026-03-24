# Qual filme assistir hoje

**Aluno:** Erick

## Objetivo do dashboard
O objetivo desse trabalho é fazer um sistema no Streamlit para ajudar uma pessoa que não sabe o que assistir a escolher um filme, usando dados de um arquivo CSV.

## Filtros utilizados
- Gênero: Um selectbox para escolher o tipo de filme que a pessoa quer.
- Nota mínima: Um slider para filtrar os filmes ruins.
- Duração máxima: Um slider pro tempo máximo de filme.
- Ano: Um slider com dois pontos pra escolher o intervalo de lançamento.

## Gráficos
Foram feitos três gráficos simples usando o próprio streamlit:
1. Gráfico de barras mostrando a quantidade de filmes por nota.
2. Gráfico de barras com os gêneros dos filmes filtrados.
3. Gráfico de linhas mostrando a quantidade de filmes lançados por ano.

## Principais dificuldades encontradas
O arquivo do kaggle era muito pesado e demorava pra carregar no streamlit toda vez que eu mudava algo no código. Além disso, a coluna de gêneros era muito confusa de arrumar porque vinha cheia de chaves e dicionários dentro de uma string.