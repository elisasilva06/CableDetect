
"""
app.py

Aplicação principal do CableDetect.

Responsável pela interface com o usuário, configuração
dos parâmetros da linha de transmissão e apresentação
dos resultados da simulação TDR.
"""

import streamlit as st
from visualizacao_linha import gerar_esquema_linha

from calculos import (
    VELOCIDADE_PROPAGACAO_PADRAO,
    calcular_coeficiente_reflexao,
    calcular_distancia
)

from simulacao import (
    gerar_sinais_tdr,
    gerar_grafico_sinais
)


# ============================================================
# 1. CONFIGURAÇÃO DA PÁGINA
# ============================================================

st.set_page_config(
    page_title="CableDetect",
    page_icon="📡",
    layout="wide"
)


# ============================================================
# 2. CABEÇALHO DA APLICAÇÃO
# ============================================================

st.title("CableDetect")
st.subheader("Simulador de Detecção de Falhas em Cabos")

st.write(
    """
    Simule a propagação e a reflexão de ondas em linhas de transmissão
    utilizando o princípio da Reflectometria no Domínio do Tempo (TDR).
    """
)

st.divider()


# ============================================================
# 3. CONFIGURAÇÃO DA SIMULAÇÃO
# ============================================================

st.header("Configuração da linha de transmissão")

with st.form("formulario_simulacao"):

    coluna1, coluna2 = st.columns(2)

    with coluna1:

        comprimento_cabo = st.number_input(
            "Comprimento total do cabo (m)",
            min_value=1.0,
            value=100.0,
            step=10.0
        )

        distancia_falha = st.number_input(
            "Posição da descontinuidade (m)",
            min_value=0.0,
            value=50.0,
            step=5.0
        )

    with coluna2:

        velocidade = st.number_input(
            "Velocidade de propagação (m/s)",
            min_value=1.0,
            value=float(VELOCIDADE_PROPAGACAO_PADRAO),
            step=1e7,
            format="%.2e"
        )

        tipo_terminacao = st.selectbox(
            "Condição da terminação",
            options=[
                "Circuito aberto",
                "Curto-circuito",
                "Carga adaptada"
            ]
        )

    executar_simulacao = st.form_submit_button(
        "Executar simulação",
        width="stretch"
    )


# ============================================================
# 4. PROCESSAMENTO DA SIMULAÇÃO
# ============================================================

if executar_simulacao:

    # Verifica se a posição da descontinuidade está dentro do cabo.
    if distancia_falha > comprimento_cabo:

        st.error(
            "A posição da descontinuidade não pode ser maior "
            "que o comprimento total do cabo."
        )

    else:

        # ----------------------------------------------------
        # 4.1 Determinação da impedância da terminação
        # ----------------------------------------------------

        impedancia_caracteristica = 50.0

        if tipo_terminacao == "Circuito aberto":
            impedancia_carga = float("inf")

        elif tipo_terminacao == "Curto-circuito":
            impedancia_carga = 0.0

        else:
            # Carga adaptada: impedância da carga igual à da linha.
            impedancia_carga = impedancia_caracteristica

        # Calcula o coeficiente de reflexão.
        coeficiente_reflexao = calcular_coeficiente_reflexao(
            impedancia_carga,
            impedancia_caracteristica
        )

        # ----------------------------------------------------
        # 4.2 Geração dos sinais
        # ----------------------------------------------------

        resultado = gerar_sinais_tdr(
            distancia_falha=distancia_falha,
            velocidade=velocidade,
            coeficiente_reflexao=coeficiente_reflexao
        )

        # ----------------------------------------------------
        # 4.3 Apresentação dos resultados
        # ----------------------------------------------------

        st.divider()
        st.header("Resultados da simulação")

        st.write(f"**Condição simulada:** {tipo_terminacao}")

        st.write(
            f"**Comprimento total do cabo:** "
            f"{comprimento_cabo:.2f} m"
        )

        # Verifica se houve reflexão do sinal.
        if coeficiente_reflexao != 0:

            # Calcula a distância somente quando existe reflexão.
            distancia_estimada = calcular_distancia(
                velocidade,
                resultado["tempo_retorno"]
            )

            coluna1, coluna2, coluna3 = st.columns(3)

            coluna1.metric(
                "Tempo de retorno",
                f"{resultado['tempo_retorno'] * 1e6:.4f} µs"
            )

            coluna2.metric(
                "Distância estimada",
                f"{distancia_estimada:.2f} m"
            )

            coluna3.metric(
                "Coeficiente de reflexão",
                f"{coeficiente_reflexao:.2f}"
            )

            st.success(
                "Reflexão detectada! O sinal refletido permite "
                "estimar a posição da descontinuidade."
            )

        else:

            # Não existe reflexão que permita localizar a falha.
            st.metric(
                "Coeficiente de reflexão",
                f"{coeficiente_reflexao:.2f}"
            )

            st.info(
                """
                **Nenhuma reflexão detectada.**

                A carga está adaptada à impedância característica
                da linha. Como não há sinal refletido, o TDR não
                consegue determinar a distância da descontinuidade
                nesta condição.
                """
            )

       
        # ----------------------------------------------------
        # 4.4 Exibição do gráfico dos sinais
        # ----------------------------------------------------

        st.subheader("Visualização dos sinais")

        grafico = gerar_grafico_sinais(resultado)

        st.plotly_chart(
            grafico,
            width="stretch"
        )

        # ----------------------------------------------------
        # 4.5 Esquema visual da linha de transmissão
        # ----------------------------------------------------

        st.subheader("Esquema da linha de transmissão")

        esquema = gerar_esquema_linha(
            comprimento_cabo=comprimento_cabo,
            distancia_falha=distancia_falha,
            tipo_terminacao=tipo_terminacao,
            coeficiente_reflexao=coeficiente_reflexao
        )

        st.plotly_chart(
            esquema,
            width="stretch"
        )

        st.caption(
            "Representação estática e simplificada. "
            "As setas indicam o sentido da propagação, "
            "não a posição instantânea dos pulsos."
        )

        # ----------------------------------------------------
        # 4.6 Finalização da simulação
        # ----------------------------------------------------

        st.success("Simulação concluída com sucesso!")
