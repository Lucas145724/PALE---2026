#BIBLIOTECAS:
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

#CONFIGURAÇÃO DA PÁGINA WEB:
st.set_page_config(page_title="Dashboard de Indicadores", layout="wide")

#TITULO:
st.title("Dashboard - Dados Gerais - IBGE")

#SUBTITULO:
st.markdown("População residente, por cor ou raça, segundo a situação do domicílio e o sexo - São Paulo - 2015")

#DIVISÓRIA:
st.divider()

#ORGANIZAÇÃO DO LAYOUT DA PÁGINA EM 2 COLUNAS:
col1, col2 = st.columns([1.5, 1.4]) 

#ARQUIVO .xlsx E DATAFRAME:
df_vendas = pd.read_excel('Planilha_Reestruturada.xlsx', sheet_name='Mulheres')

#CRIA A ÁREA DOS GRÁFICOS:
fig_vendas, ax_vendas = plt.subplots(figsize=(6,6))

#DEFINE O GRÁFICO DE BARRAS:
ax_vendas.bar(df_vendas['Raça'], df_vendas['Quantidade'], color="#C659E8")

#TITULO X:
ax_vendas.set_xlabel('Raça')

#TITULO Y:
ax_vendas.set_ylabel('Número de Mulheres Urbanas residentes, por raça')

#EXIBE O GRÁFICO NA PRIMEIRA COLUNA:
with col1:
    st.subheader("MULHERES POR RAÇA - URBANAS")
    st.pyplot(fig_vendas)



##### CRIAÇÃO DO GRÁFICO DE SETORES (PIZZA) #####

#ACESSA O ARQUIVO .xlsx E CRIA OOUTRO DATAFRAME:
df_navegadores = pd.read_excel('Planilha_Reestruturada.xlsx', sheet_name='Homens')

#CRIA A ÁREA DOS GRÁFICOS:
fig_navegadores, ax_navegadores = plt.subplots(figsize=(6,6))

#DEFINE O GRÁFICO DE SETORES (PIZZA):
ax_navegadores.pie(df_navegadores['Quantidade2'], labels=df_navegadores['Raça2'], autopct='%1.1f%%', startangle=140, colors=["#AAD559", "#2C94A0", "#D62767", "#9262BE", "#8C564B"])

#TITULO DO GRÁFICO DE SETORES (PIZZA)
ax_navegadores.set_title('Número de Homens Rurais residentes, por raça')

#EXIBE O GRÁFICO NA SEGUNDA COLUNA:
with col2:
    st.subheader("HOMENS POR RAÇA - RURAIS")
    st.pyplot(fig_navegadores)