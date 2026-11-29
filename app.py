
"""Ponto de entrada e navegação do CableDetect."""

import streamlit as st

st.set_page_config(
    page_title="CableDetect",
    page_icon="📡",
    layout="wide",
    initial_sidebar_state="expanded",
)

paginas = [
    st.Page(
        "telas/simulacao_tdr.py",
        title="Simulação TDR",
        icon=":material/cable:",
        default=True,
    ),
    st.Page(
        "telas/analise_calculos.py",
        title="Análise e Cálculos",
        icon=":material/calculate:",
    ),
]

with st.sidebar:
    st.title("CableDetect")
    st.caption("Simulação e análise de linhas de transmissão")
    st.divider()

pagina = st.navigation(paginas)

pagina.run()
