
"""
CableDetect — Análise e Cálculos.

Ferramentas para localização estimada de descontinuidades,
cálculo da velocidade de propagação e estimativa do
comprimento de cabos.

Apresenta desenvolvimento matemático, tabela de resultados,
gráfico temporal e representação física interativa da linha.

Modelo didático: linha ideal, sem perdas, com tempo de
retorno conhecido e uma única reflexão positiva ilustrativa.
"""

import numpy as np
import plotly.graph_objects as go
import streamlit as st

from calculos import (
    VELOCIDADE_PROPAGACAO_PADRAO,
    calcular_distancia,
)


# ============================================================
# 1. CONSTANTES E IDENTIDADE VISUAL
# ============================================================

COR_INCIDENTE = "#527DE5"
COR_REFLETIDA = "#EE7181"
COR_RESULTANTE = "#24A698"
COR_LINHA = "#9AA8BA"
COR_TERMINACAO = "#F3B544"

VELOCIDADE_LUZ = 299_792_458


# ============================================================
# 2. FUNÇÕES AUXILIARES
# ============================================================

def gerar_grafico_temporal(tempo_us):
    """
    Gera pulsos gaussianos para ilustrar o intervalo
    entre o envio e o retorno do sinal.

    Considera uma reflexão positiva idealizada.
    """

    centro_incidente = 1.0
    centro_refletido = centro_incidente + tempo_us

    # Ajusta a largura para separar pulsos muito próximos.
    largura = min(0.08, max(0.000001, tempo_us / 5))

    tempo_final = centro_refletido + max(0.5, 4 * largura)

    eixo_tempo = np.linspace(
        0,
        tempo_final,
        2500,
    )

    incidente = np.exp(
        -((eixo_tempo - centro_incidente) ** 2)
        / (2 * largura ** 2)
    )

    # Coeficiente de reflexão ilustrativo: Γ = +1.
    refletido = np.exp(
        -((eixo_tempo - centro_refletido) ** 2)
        / (2 * largura ** 2)
    )

    resultante = incidente + refletido

    figura = go.Figure()

    figura.add_trace(
        go.Scatter(
            x=eixo_tempo,
            y=incidente,
            name="Pulso incidente",
            mode="lines",
            line=dict(
                color=COR_INCIDENTE,
                width=2.5,
            ),
        )
    )

    figura.add_trace(
        go.Scatter(
            x=eixo_tempo,
            y=refletido,
            name="Pulso refletido",
            mode="lines",
            line=dict(
                color=COR_REFLETIDA,
                width=2.5,
            ),
        )
    )

    figura.add_trace(
        go.Scatter(
            x=eixo_tempo,
            y=resultante,
            name="Sinal resultante",
            mode="lines",
            line=dict(
                color=COR_RESULTANTE,
                width=2.5,
                dash="dash",
            ),
        )
    )

    figura.add_vline(
        x=centro_incidente,
        line_dash="dot",
        line_color="#818B9A",
    )

    figura.add_vline(
        x=centro_refletido,
        line_dash="dot",
        line_color="#818B9A",
    )

    figura.update_layout(
        title="Propagação e reflexão do sinal",
        xaxis_title="Tempo (µs)",
        yaxis_title="Amplitude normalizada",
        yaxis=dict(range=[-0.1, 1.35]),
        legend_title="Sinais",
        hovermode="x unified",
        height=430,
        margin=dict(l=35, r=20, t=55, b=35),
    )

    return figura


def gerar_visualizacao_cabo(distancia, etapa):
    """
    Representa uma linha ideal terminada em circuito aberto.

    O marcador indica esquematicamente o pulso na etapa
    selecionada, sem representar uma medição em tempo real.
    """

    figura = go.Figure()

    comprimento = distancia

    # Fonte TDR.
    figura.add_shape(
        type="rect",
        x0=-0.24 * comprimento,
        x1=-0.04 * comprimento,
        y0=-0.38,
        y1=0.38,
        line=dict(
            color=COR_INCIDENTE,
            width=2,
        ),
        fillcolor="rgba(82,125,229,0.13)",
    )

    figura.add_annotation(
        x=-0.14 * comprimento,
        y=0,
        text="<b>Fonte<br>TDR</b>",
        showarrow=False,
        font=dict(
            size=12,
            color="#DCE5F5",
        ),
    )

    # Condutores.
    for altura in (-0.15, 0.15):

        figura.add_shape(
            type="line",
            x0=0,
            x1=comprimento,
            y0=altura,
            y1=altura,
            line=dict(
                color=COR_LINHA,
                width=4,
            ),
        )

        # Terminação aberta.
        figura.add_trace(
            go.Scatter(
                x=[comprimento],
                y=[altura],
                mode="markers",
                marker=dict(
                    size=12,
                    color="#15191F",
                    line=dict(
                        color=COR_TERMINACAO,
                        width=2.5,
                    ),
                ),
                hoverinfo="skip",
                showlegend=False,
            )
        )

    figura.add_annotation(
        x=comprimento,
        y=0.55,
        text=(
            "<b>Extremidade aberta</b><br>"
            f"{comprimento:.2f} m"
        ),
        showarrow=False,
        font=dict(
            color=COR_TERMINACAO,
            size=12,
        ),
    )

    # Etapas didáticas da propagação.
    if etapa == "1. Envio":

        posicao = 0.30 * comprimento
        destino = 0.55 * comprimento
        cor = COR_INCIDENTE

        descricao = "Pulso incidente"
        explicacao = (
            "A fonte TDR envia um pulso elétrico que "
            "se propaga em direção à extremidade do cabo."
        )

    elif etapa == "2. Reflexão":

        posicao = comprimento
        destino = None
        cor = COR_TERMINACAO

        descricao = "Reflexão na extremidade"
        explicacao = (
            "O pulso encontra a extremidade aberta. "
            "Como estamos considerando uma linha ideal, "
            "a onda de tensão é refletida com polaridade positiva."
        )

    else:

        posicao = 0.55 * comprimento
        destino = 0.30 * comprimento
        cor = COR_REFLETIDA

        descricao = "Pulso refletido"
        explicacao = (
            "A onda refletida retorna em direção à fonte TDR. "
            "O intervalo entre o envio e o retorno permite "
            "calcular a distância até o ponto refletor."
        )

    # Marcador do pulso.
    figura.add_trace(
        go.Scatter(
            x=[posicao],
            y=[0],
            mode="markers",
            marker=dict(
                size=20,
                color=cor,
                symbol="diamond",
                line=dict(
                    color="#FFFFFF",
                    width=1,
                ),
            ),
            name=descricao,
            hovertemplate=descricao + "<extra></extra>",
        )
    )

    # Seta de propagação.
    if destino is not None:

        figura.add_annotation(
            x=destino,
            y=0,
            ax=posicao,
            ay=0,
            xref="x",
            yref="y",
            axref="x",
            ayref="y",
            text="",
            showarrow=True,
            arrowhead=3,
            arrowsize=1.4,
            arrowwidth=3,
            arrowcolor=cor,
        )

    figura.add_annotation(
        x=comprimento / 2,
        y=-0.54,
        text=f"<b>{descricao}</b>",
        showarrow=False,
        font=dict(
            color=cor,
            size=13,
        ),
    )

    figura.update_layout(
        title="Representação física da linha",
        height=350,
        margin=dict(l=20, r=20, t=65, b=35),
        showlegend=False,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        xaxis=dict(
            title="Posição ao longo do cabo (m)",
            range=[
                -0.30 * comprimento,
                1.16 * comprimento,
            ],
            showgrid=True,
            zeroline=False,
            color="#A8B4C3",
        ),
        yaxis=dict(
            range=[-0.85, 0.9],
            visible=False,
            fixedrange=True,
        ),
    )

    return figura, explicacao


# ============================================================
# 3. CABEÇALHO DA PÁGINA
# ============================================================

st.title("Análise e Cálculos")

st.write(
    "Utilize as relações da Reflectometria no Domínio "
    "do Tempo para estimar distâncias, calcular a "
    "velocidade de propagação ou determinar o "
    "comprimento de um cabo."
)

st.divider()


# ============================================================
# 4. SELEÇÃO DA OPERAÇÃO
# ============================================================

operacoes = {
    "Localizador de falhas": (
        "Estime a distância até uma descontinuidade "
        "utilizando a velocidade e o tempo de retorno."
    ),
    "Calculadora de velocidade": (
        "Calcule a velocidade de propagação a partir "
        "de uma distância conhecida e do tempo de retorno."
    ),
    "Estimador de comprimento do cabo": (
        "Estime o comprimento de um cabo considerando "
        "uma reflexão conhecida na extremidade."
    ),
}

operacao = st.selectbox(
    "O que você deseja calcular?",
    options=list(operacoes),
)

st.info(operacoes[operacao])


# ============================================================
# 5. CONFIGURAÇÃO DOS PARÂMETROS
# ============================================================

st.subheader("Parâmetros da análise")

with st.form("formulario_analise"):

    coluna1, coluna2 = st.columns(2)

    with coluna1:

        tempo_us = st.number_input(
            "Tempo de retorno (µs)",
            min_value=0.000001,
            value=0.5,
            step=0.1,
            format="%.6f",
            help=(
                "Intervalo de tempo entre o envio "
                "do pulso e seu retorno."
            ),
        )

    with coluna2:

        if operacao == "Calculadora de velocidade":

            distancia_conhecida = st.number_input(
                "Distância conhecida (m)",
                min_value=0.000001,
                value=50.0,
                step=5.0,
                format="%.3f",
            )

        else:

            velocidade = st.number_input(
                "Velocidade de propagação (m/s)",
                min_value=1.0,
                value=float(VELOCIDADE_PROPAGACAO_PADRAO),
                step=1e7,
                format="%.2e",
            )

    calcular = st.form_submit_button(
        "Calcular e analisar",
        type="primary",
        width="stretch",
    )


# ============================================================
# 6. ARMAZENAMENTO DO RESULTADO
# ============================================================

# Mantém os resultados quando o usuário altera a etapa
# de visualização, sem precisar executar o cálculo novamente.

if calcular:

    tempo_s = tempo_us * 1e-6

    if operacao == "Calculadora de velocidade":

        distancia_resultado = distancia_conhecida

        velocidade_resultado = (
            2 * distancia_conhecida / tempo_s
        )

        titulo_resultado = "Velocidade estimada"

        valor_resultado = (
            f"{velocidade_resultado:.2e} m/s"
        )

        velocidade_utilizada = velocidade_resultado

    else:

        distancia_resultado = calcular_distancia(
            velocidade,
            tempo_s,
        )

        velocidade_utilizada = velocidade

        if operacao == "Localizador de falhas":

            titulo_resultado = (
                "Distância até a descontinuidade"
            )

        else:

            titulo_resultado = (
                "Comprimento estimado do cabo"
            )

        valor_resultado = (
            f"{distancia_resultado:.2f} m"
        )

    percurso_total = 2 * distancia_resultado

    st.session_state["resultado_analise"] = {
        "operacao": operacao,
        "tempo_us": tempo_us,
        "tempo_s": tempo_s,
        "distancia": distancia_resultado,
        "velocidade": velocidade_utilizada,
        "percurso": percurso_total,
        "titulo": titulo_resultado,
        "valor": valor_resultado,
    }


# ============================================================
# 7. APRESENTAÇÃO DO RESULTADO
# ============================================================

resultado = st.session_state.get("resultado_analise")

# Não apresenta cálculos antigos ao trocar de operação.
if resultado is not None and resultado["operacao"] == operacao:

    tempo_us = resultado["tempo_us"]
    tempo_s = resultado["tempo_s"]

    distancia_resultado = resultado["distancia"]
    velocidade_utilizada = resultado["velocidade"]
    percurso_total = resultado["percurso"]

    st.divider()
    st.header("Resultado da análise")

    coluna1, coluna2, coluna3 = st.columns(3)

    coluna1.metric(
        resultado["titulo"],
        resultado["valor"],
    )

    coluna2.metric(
        "Tempo de retorno",
        f"{tempo_us:.4f} µs",
    )

    coluna3.metric(
        "Percurso de ida e volta",
        f"{percurso_total:.2f} m",
    )

    if velocidade_utilizada >= VELOCIDADE_LUZ:

        st.warning(
            "A velocidade calculada ou configurada "
            "é igual ou superior à velocidade da luz "
            "no vácuo. Verifique os parâmetros."
        )

    # ========================================================
    # 8. DESENVOLVIMENTO MATEMÁTICO
    # ========================================================

    st.subheader("Desenvolvimento matemático")

    with st.expander(
        "Visualizar cálculo passo a passo",
        expanded=True,
    ):

        st.markdown("**1. Dados utilizados**")

        st.write(
            f"Tempo de retorno: **{tempo_us:.6f} µs**"
        )

        st.latex(
            rf"\Delta t = {tempo_s:.8e}\ \mathrm{{s}}"
        )

        if operacao == "Calculadora de velocidade":

            st.write(
                f"Distância conhecida: "
                f"**{distancia_resultado:.3f} m**"
            )

            st.markdown("**2. Equação utilizada**")

            st.latex(
                r"v = \frac{2d}{\Delta t}"
            )

            st.markdown("**3. Substituição dos valores**")

            st.latex(
                rf"v = \frac{{2 \times "
                rf"{distancia_resultado:.3f}}}"
                rf"{{{tempo_s:.8e}}}"
            )

            st.markdown("**4. Resultado**")

            st.latex(
                rf"v = {velocidade_utilizada:.4e}"
                rf"\ \mathrm{{m/s}}"
            )

        else:

            st.write(
                f"Velocidade de propagação: "
                f"**{velocidade_utilizada:.2e} m/s**"
            )

            st.markdown("**2. Equação utilizada**")

            st.latex(
                r"d = \frac{v\Delta t}{2}"
            )

            st.markdown("**3. Substituição dos valores**")

            st.latex(
                rf"d = \frac{{"
                rf"{velocidade_utilizada:.4e}"
                rf" \times {tempo_s:.8e}}}{{2}}"
            )

            st.markdown("**4. Resultado**")

            st.latex(
                rf"d = {distancia_resultado:.3f}"
                rf"\ \mathrm{{m}}"
            )

        st.caption(
            "O fator 2 representa o percurso "
            "de ida e volta do sinal."
        )

    # ========================================================
    # 9. TABELA DE RESULTADOS
    # ========================================================

    st.subheader("Resumo dos parâmetros")

    dados_tabela = [
        {
            "Grandeza": "Tempo de retorno",
            "Valor": f"{tempo_us:.6f}",
            "Unidade": "µs",
        },
        {
            "Grandeza": "Velocidade de propagação",
            "Valor": f"{velocidade_utilizada:.4e}",
            "Unidade": "m/s",
        },
        {
            "Grandeza": "Percurso de ida e volta",
            "Valor": f"{percurso_total:.3f}",
            "Unidade": "m",
        },
        {
            "Grandeza": (
                "Comprimento estimado"
                if operacao
                == "Estimador de comprimento do cabo"
                else "Distância até o ponto refletor"
            ),
            "Valor": f"{distancia_resultado:.3f}",
            "Unidade": "m",
        },
    ]

    st.dataframe(
        dados_tabela,
        hide_index=True,
        width="stretch",
    )

    # ========================================================
    # 10. GRÁFICO TEMPORAL
    # ========================================================

    st.divider()
    st.header("Visualização dos sinais")

    st.write(
        "O gráfico apresenta um pulso incidente "
        "e uma reflexão positiva idealizada. "
        "A diferença de tempo entre os centros "
        "dos pulsos corresponde ao tempo informado."
    )

    figura_sinais = gerar_grafico_temporal(
        tempo_us,
    )

    st.plotly_chart(
        figura_sinais,
        width="stretch",
    )

    st.info(
        f"O intervalo entre os centros dos pulsos "
        f"é de **{tempo_us:.4f} µs**. "
        f"Para a velocidade de "
        f"**{velocidade_utilizada:.2e} m/s**, "
        f"a distância calculada é de "
        f"**{distancia_resultado:.2f} m**."
    )

    st.caption(
        "Gráfico sintético. A reflexão positiva "
        "é apenas uma hipótese de visualização. "
        "O tempo e a velocidade, isoladamente, "
        "não permitem determinar a condição elétrica."
    )

    # ========================================================
    # 11. VISUALIZAÇÃO FÍSICA DO CABO
    # ========================================================

    st.divider()
    st.header("O que acontece dentro do cabo?")

    st.write(
        "Selecione uma etapa para visualizar "
        "a propagação do pulso ao longo da linha."
    )

    etapa = st.radio(
        "Etapa da propagação",
        options=[
            "1. Envio",
            "2. Reflexão",
            "3. Retorno",
        ],
        horizontal=True,
        key="etapa_cabo",
    )

    figura_cabo, explicacao = gerar_visualizacao_cabo(
        distancia=distancia_resultado,
        etapa=etapa,
    )

    st.plotly_chart(
        figura_cabo,
        width="stretch",
    )

    st.info(explicacao)

    coluna1, coluna2 = st.columns(2)

    coluna1.metric(
        "Distância até o ponto refletor",
        f"{distancia_resultado:.2f} m",
    )

    coluna2.metric(
        "Percurso total",
        f"{percurso_total:.2f} m",
    )

    st.caption(
        "Representação esquemática de uma linha "
        "ideal com extremidade aberta. "
        "O marcador indica uma etapa ilustrativa, "
        "não uma posição medida em tempo real."
    )

    # ========================================================
    # 12. INTERPRETAÇÃO FÍSICA
    # ========================================================

    st.divider()
    st.header("Interpretação do resultado")

    if operacao == "Localizador de falhas":

        st.write(
            f"Considerando a velocidade de "
            f"**{velocidade_utilizada:.2e} m/s** "
            f"e o tempo de retorno de "
            f"**{tempo_us:.4f} µs**, "
            f"o sinal percorreu "
            f"**{percurso_total:.2f} m** "
            f"na ida e volta. "
            f"Assim, o ponto responsável pela "
            f"reflexão está estimado a "
            f"**{distancia_resultado:.2f} m** "
            f"da fonte."
        )

    elif operacao == "Calculadora de velocidade":

        st.write(
            f"Como a distância conhecida até o "
            f"ponto refletor é de "
            f"**{distancia_resultado:.2f} m**, "
            f"o sinal percorre "
            f"**{percurso_total:.2f} m** "
            f"na ida e volta. "
            f"Dividindo esse percurso pelo tempo "
            f"de **{tempo_us:.4f} µs**, "
            f"obtemos a velocidade estimada de "
            f"**{velocidade_utilizada:.2e} m/s**."
        )

    else:

        st.write(
            f"Considerando uma reflexão conhecida "
            f"na extremidade do cabo, a velocidade "
            f"de **{velocidade_utilizada:.2e} m/s** "
            f"e o tempo de retorno de "
            f"**{tempo_us:.4f} µs** "
            f"indicam um comprimento estimado de "
            f"**{distancia_resultado:.2f} m**."
        )

    st.success("Análise concluída com sucesso!")

else:

    st.caption(
        "Configure os parâmetros e clique em "
        "'Calcular e analisar' para visualizar "
        "os resultados."
    )
