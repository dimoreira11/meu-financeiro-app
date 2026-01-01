import streamlit as st
import pandas as pd
from datetime import datetime
import pandas as pd

# Configuração da Página
st.set_page_config(page_title="FinancBot Pro", layout="centered")

st.title("💰 FinancBot: Gestor Pessoal")

# --- BANCO DE DADOS SIMULADO (Pode ser conectado ao Google Sheets) ---
if 'historico' not in st.session_state:
    st.session_state.historico = pd.DataFrame(columns=['Data', 'Hora', 'Descrição', 'Categoria', 'Valor'])

# --- SIDEBAR: Comandos de Relatório ---
st.sidebar.header("Comandos")
if st.sidebar.button("📊 Relatório Parcial"):
    st.sidebar.write(f"Total gasto até agora: R$ {st.session_state.historico['Valor'].sum():.2f}")

# --- ABA DE LANÇAMENTO ---
tab1, tab2, tab3 = st.tabs(["Lançar Gasto", "Relatórios", "Configurações"])

with tab1:
    st.subheader("O que você gastou agora?")
    entrada = st.text_input("Exemplo: 35.50 mercado", placeholder="Digite valor e descrição...")
    categoria = st.selectbox("Categoria", ["Alimentação", "Transporte", "Lazer", "Saúde", "Moradia", "Outros"])
    
    if st.button("Registrar Gasto"):
        if entrada:
            try:
                # Lógica para separar número de texto
                partes = entrada.split(" ", 1)
                valor = float(partes[0].replace(',', '.'))
                desc = partes[1] if len(partes) > 1 else "Sem descrição"
                
                novo_gasto = {
                    'Data': datetime.now().strftime("%d/%m/%Y"),
                    'Hora': datetime.now().strftime("%H:%M:%S"),
                    'Descrição': desc,
                    'Categoria': categoria,
                    'Valor': valor
                }
                
                st.session_state.historico = pd.concat([st.session_state.historico, pd.DataFrame([novo_gasto])], ignore_index=True)
                st.success(f"Registrado: R$ {valor} em {categoria}")
            except:
                st.error("Formato inválido. Use: 'VALOR DESCRIÇÃO'")

with tab2:
    st.subheader("Análise Mensal")
    if not st.session_state.historico.empty:
        total = st.session_state.historico['Valor'].sum()
        st.metric("Gasto Total", f"R$ {total:.2f}")
        
        # Gráfico por Categoria
        chart_data = st.session_state.historico.groupby('Categoria')['Valor'].sum()
        st.bar_chart(chart_data)
        
        # Tabela Organizada
        st.dataframe(st.session_state.historico, use_container_width=True)
    else:
        st.info("Nenhum dado registrado ainda.")

with tab3:
    st.button("Exportar para Excel/CSV")
    if st.button("Limpar Todos os Dados"):
        st.session_state.historico = pd.DataFrame(columns=['Data', 'Hora', 'Descrição', 'Categoria', 'Valor'])
        st.rerun()
