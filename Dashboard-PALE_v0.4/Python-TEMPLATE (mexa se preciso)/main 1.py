#BIBLIOTECAS:
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

#CONFIGURAÇÃO DA PÁGINA WEB:
st.set_page_config(page_title="Dashboard de Indicadores", layout="wide")

#TITULO:
st.title("Dashboard - Dados Gerais sobre sedentarismo - IBGE")

#SUBTITULO:
st.markdown("Tempo de atividade física da população Jovem dentre as idades de 13 a 17 anos, segundo as regiões brasileiras - São Paulo - 2015")

#DIVISÓRIA:
st.divider()

#ORGANIZAÇÃO DO LAYOUT DA PÁGINA EM 2 COLUNAS:
col1, col2, col3 = st.columns([1.5, 1.5, 1.5]) 

#ARQUIVO .xlsx E DATAFRAME:
df_sedentarismo = pd.read_excel('planilha_Reestruturada.xlsx', sheet_name='EdFisica')
print(df_sedentarismo)

#CRIA A ÁREA DOS GRÁFICOS:
fig_sedentarismo, ax_sedentarismo = plt.subplots(figsize=(6,6))

#DEFINE O GRÁFICO DE BARRAS:
ax_sedentarismo.bar(df_sedentarismo['Regiao'], df_sedentarismo['1 a 149 minutos'], color="#C659E8")

#TITULO X:
ax_sedentarismo.set_xlabel('Regiao')

#TITULO Y:
ax_sedentarismo.set_ylabel('Tempo gasto por jovens em atividade física (minutos)')

#EXIBE O GRÁFICO NA PRIMEIRA COLUNA:
with col1:
    st.subheader("JOVENS POR REGIÃO - 1 a 149 minutos de atividade física")
    st.pyplot(fig_sedentarismo)


#####[SEGUNDO GRÁFICO]#####


#ARQUIVO .xlsx E DATAFRAME:
df_sedentarismo2 = pd.read_excel('planilha_Reestruturada.xlsx', sheet_name='EdFisica')
print(df_sedentarismo2)

#CRIA A ÁREA DOS GRÁFICOS:
fig_sedentarismo2, ax_sedentarismo2 = plt.subplots(figsize=(6,6))
#DEFINE O GRÁFICO DE BARRAS:
ax_sedentarismo2.bar(df_sedentarismo2['Regiao'], df_sedentarismo2['150 a 299 minutos'], color="#FF9A9A")

#TITULO X:
ax_sedentarismo2.set_xlabel('Regiao')
#TITULO Y:
ax_sedentarismo2.set_ylabel('Tempo gasto por jovens em atividade física (minutos)')

#EXIBE O GRÁFICO NA PRIMEIRA COLUNA:
with col2:
    st.subheader("JOVENS POR REGIÃO - 150 a 299 minutos de atividade física")
    st.pyplot(fig_sedentarismo2)

#####[TERCEIRO GRÁFICO]#####


#ARQUIVO .xlsx E DATAFRAME:
df_sedentarismo3 = pd.read_excel('planilha_Reestruturada.xlsx', sheet_name='EdFisica')
print(df_sedentarismo3)

#CRIA A ÁREA DOS GRÁFICOS:
fig_sedentarismo3, ax_sedentarismo3 = plt.subplots(figsize=(6,6))
#DEFINE O GRÁFICO DE BARRAS:
ax_sedentarismo3.bar(df_sedentarismo3['Regiao'], df_sedentarismo3['300 ou mais minutos'], color="#DFFFCD")

#TITULO X:
ax_sedentarismo3.set_xlabel('Regiao')
#TITULO Y:
ax_sedentarismo3.set_ylabel('Tempo gasto por jovens em atividade física (minutos)')

#EXIBE O GRÁFICO NA PRIMEIRA COLUNA:
with col3:
    st.subheader("JOVENS POR REGIÃO - 300 ou mais minutos de atividade física")
    st.pyplot(fig_sedentarismo3)




