#-  -   -   -   -   -   -   -   -   -   
###         biliotecas
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

#-  -   -   -   -   -   -   -   -   -   
###         corpo

#CONFIGURAÇÃO DA PÁGINA WEB:
st.set_page_config(page_title="Dashboard de Indicadores", layout="wide")

#TITULO:
st.title("Dashboard - Dados Gerais sobre violência na internet - IBGE")

#SUBTITULO:
st.markdown("Gráfico do SENAC")

#DIVISÓRIA:
st.divider()

#ORGANIZAÇÃO DO LAYOUT DA PÁGINA EM 2 COLUNAS:
col1, col2, col3, col4 = st.columns([7, 7, 7, 7]) 

#ARQUIVO .xlsx E DATAFRAME:
df_ameaca = pd.read_excel('PESQUISA 2026.xlsx', sheet_name='UltraReestruturado')
df_ameaca = df_ameaca.dropna()

# print(df_ameaca['Com que frequência você joga videogames?'])
# print(df_ameaca['ValorA'])

# #CRIA A ÁREA DOS GRÁFICOS:
fig_ameaca, ax_ameaca = plt.subplots(figsize=(9, 9))

# #DEFINE O GRÁFICO DE BARRAS:
ax_ameaca.bar(df_ameaca['Com que frequência você joga videogames?'], df_ameaca['ValorA'], color="#C659E8")

# #TITULO X:
ax_ameaca.set_xlabel('Frequência')

# #TITULO Y:
ax_ameaca.set_ylabel('Valor')

#EXIBE O GRÁFICO NA PRIMEIRA COLUNA:
with col1:
    st.subheader("SENAC - Frequência no uso de videogame")
    st.pyplot(fig_ameaca)

##
##  2º GRÁFICO
##

# #ARQUIVO .xlsx E DATAFRAME:
df_ameaca2 = pd.read_excel('PESQUISA 2026.xlsx', sheet_name='UltraReestruturado')
df_ameaca2 = df_ameaca2.dropna()

# print(df_ameaca['Em média, quantas horas por dia você passa jogando?'])
# print(df_ameaca['ValorB'])

# #CRIA A ÁREA DOS GRÁFICOS:
fig_ameaca2, ax_ameaca2 = plt.subplots(figsize=(9, 9))

#DEFINE O GRÁFICO DE BARRAS:
ax_ameaca2.bar(df_ameaca2['Em média, quantas horas por dia você passa jogando?'], df_ameaca2['ValorB'], color="#DC143C")

#TITULO X:
ax_ameaca2.set_xlabel('Tempo')

#TITULO Y:
ax_ameaca2.set_ylabel('N. de pessoas')

with col2:
    st.subheader("SENAC - Período médio no uso de jogos")
    st.pyplot(fig_ameaca2)

# ##
# ##  3º GRÁFICO
# ##

st.slider("This is a slider")

df_ameaca3 = pd.read_excel('PESQUISA 2026.xlsx', sheet_name='UltraReestruturado')
df_ameaca3 = df_ameaca3.dropna()

#CRIA A ÁREA DOS GRÁFICOS:
fig_ameaca3, ax_ameaca3 = plt.subplots(figsize=(9, 9))

# FAZER DADOS
ax_ameaca3.pie(df_ameaca3['ValorC'], labels=df_ameaca3['Após jogar, você geralmente se sente'], autopct='%1.1f%%', startangle=140, colors=["#AAD559", "#2C94A0", "#D62767", "#9262BE", "#8C564B"])

#TITULO DO GRÁFICO DE SETORES (PIZZA)
ax_ameaca3.set_title('Sentimento das pessoas após jogar')

with col3:
    st.subheader("SENAC - Período médio no uso de jogos")
    st.pyplot(fig_ameaca3)

# ##
# ##  4º GRÁFICO
# ##

df_ameaca4 = pd.read_excel('PESQUISA 2026.xlsx', sheet_name='UltraReestruturado')
df_ameaca4 = df_ameaca4.dropna()

#CRIA A ÁREA DOS GRÁFICOS:
fig_ameaca4, ax_ameaca4 = plt.subplots(figsize=(13, 13))

# FAZER DADOS
ax_ameaca4.pie(df_ameaca4['ValorD'], labels=df_ameaca4['Você acredita que os jogos ajudam a reduzir seu estresse ou ansiedade?'], autopct='%1.1f%%', startangle=140, colors=["#AAD559", "#2C94A0", "#D62767", "#9262BE", "#8C564B"])

#TITULO DO GRÁFICO DE SETORES (PIZZA)
ax_ameaca4.set_title('Opinião em relação ao reduzimento de estresse e ansiedade e jogos, de acordo com a unidade do SENAC TABOÃO DA SERRA')

with col4:
    st.subheader("SENAC - Opinião em relação a estresse em jogos")
    st.pyplot(fig_ameaca4)

#-  -   -   -   -   -   -   -   -   -   
