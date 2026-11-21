
"""
visualizacao_linha.py

Representação física simplificada da linha de transmissão.

Exibe a fonte TDR, o trecho analisado, a posição da
descontinuidade e sua condição elétrica.

Modelo idealizado com uma única reflexão.
"""

import plotly.graph_objects as go


# Identidade visual do esquema.
COR_LINHA = "#94A3B8"
COR_INCIDENTE = "#60A5FA"
COR_REFLETIDA = "#FB7185"
COR_DESTAQUE = "#FBBF24"
COR_TEXTO = "#E2E8F0"
COR_SECUNDARIA = "#94A3B8"


def gerar_esquema_linha(
    comprimento_cabo,
    distancia_falha,
    tipo_terminacao,
    coeficiente_reflexao
):
    """
    Constrói o esquema elétrico simplificado do CableDetect.

    A posição configurada representa o término do trecho
    analisado no modelo atual.

    Parâmetros:
        comprimento_cabo (float): Comprimento nominal (m).
        distancia_falha (float): Posição da descontinuidade (m).
        tipo_terminacao (str): Condição elétrica selecionada.
        coeficiente_reflexao (float): Coeficiente de reflexão.

    Retorna:
        plotly.graph_objects.Figure: Esquema da linha.
    """

    if comprimento_cabo <= 0:
        raise ValueError("O comprimento deve ser positivo.")

    if not 0 <= distancia_falha <= comprimento_cabo:
        raise ValueError("Posição da descontinuidade inválida.")

    condicoes_validas = (
        "Circuito aberto",
        "Curto-circuito",
        "Carga adaptada"
    )

    if tipo_terminacao not in condicoes_validas:
        raise ValueError("Condição elétrica desconhecida.")

    figura = go.Figure()

    # Dimensões proporcionais ao comprimento nominal.
    margem = comprimento_cabo * 0.16
    largura_simbolo = comprimento_cabo * 0.012

    altura_superior = 0.13
    altura_inferior = -0.13

    # --------------------------------------------------------
    # 1. FONTE TDR
    # --------------------------------------------------------

    figura.add_shape(
        type="rect",
        x0=-margem * 0.90,
        x1=-margem * 0.15,
        y0=-0.26,
        y1=0.26,
        line=dict(color=COR_INCIDENTE, width=2),
        fillcolor="rgba(96,165,250,0.12)"
    )

    figura.add_annotation(
        x=-margem * 0.525,
        y=0,
        text="<b>Fonte<br>TDR</b>",
        showarrow=False,
        font=dict(size=13, color=COR_TEXTO)
    )

    # --------------------------------------------------------
    # 2. CONDUTORES DO TRECHO ANALISADO
    # --------------------------------------------------------

    for altura in [altura_superior, altura_inferior]:

        figura.add_trace(
            go.Scatter(
                x=[0, distancia_falha],
                y=[altura, altura],
                mode="lines",
                line=dict(
                    color=COR_LINHA,
                    width=5
                ),
                hoverinfo="skip",
                showlegend=False
            )
        )

    # --------------------------------------------------------
    # 3. TRECHO NOMINAL NÃO MODELADO
    # --------------------------------------------------------

    if distancia_falha < comprimento_cabo:

        for altura in [altura_superior, altura_inferior]:

            figura.add_trace(
                go.Scatter(
                    x=[distancia_falha, comprimento_cabo],
                    y=[altura, altura],
                    mode="lines",
                    line=dict(
                        color=COR_SECUNDARIA,
                        width=2,
                        dash="dot"
                    ),
                    opacity=0.55,
                    hoverinfo="skip",
                    showlegend=False
                )
            )

        figura.add_annotation(
            x=(distancia_falha + comprimento_cabo) / 2,
            y=-0.39,
            text="Trecho não modelado",
            showarrow=False,
            font=dict(
                size=11,
                color=COR_SECUNDARIA
            )
        )

    # --------------------------------------------------------
    # 4. REPRESENTAÇÃO DA CONDIÇÃO ELÉTRICA
    # --------------------------------------------------------

    if tipo_terminacao == "Circuito aberto":

        # Extremidades sem ligação elétrica.
        figura.add_trace(
            go.Scatter(
                x=[distancia_falha, distancia_falha],
                y=[altura_superior, altura_inferior],
                mode="markers",
                marker=dict(
                    symbol="circle-open",
                    size=12,
                    color=COR_DESTAQUE,
                    line=dict(
                        color=COR_DESTAQUE,
                        width=2
                    )
                ),
                hoverinfo="skip",
                showlegend=False
            )
        )

        descricao_condicao = "Circuito aberto"

    elif tipo_terminacao == "Curto-circuito":

        # Conexão entre os dois condutores.
        figura.add_trace(
            go.Scatter(
                x=[distancia_falha, distancia_falha],
                y=[altura_inferior, altura_superior],
                mode="lines",
                line=dict(
                    color=COR_DESTAQUE,
                    width=5
                ),
                hoverinfo="skip",
                showlegend=False
            )
        )

        descricao_condicao = "Curto-circuito"

    else:

        # Resistência equivalente conectando os condutores.
        figura.add_shape(
            type="rect",
            x0=distancia_falha - largura_simbolo,
            x1=distancia_falha + largura_simbolo,
            y0=-0.085,
            y1=0.085,
            line=dict(
                color=COR_DESTAQUE,
                width=2
            ),
            fillcolor="rgba(251,191,36,0.18)"
        )

        # Ligações entre resistência e condutores.
        figura.add_trace(
            go.Scatter(
                x=[distancia_falha, distancia_falha],
                y=[altura_inferior, -0.085],
                mode="lines",
                line=dict(color=COR_DESTAQUE, width=3),
                showlegend=False,
                hoverinfo="skip"
            )
        )

        figura.add_trace(
            go.Scatter(
                x=[distancia_falha, distancia_falha],
                y=[0.085, altura_superior],
                mode="lines",
                line=dict(color=COR_DESTAQUE, width=3),
                showlegend=False,
                hoverinfo="skip"
            )
        )

        descricao_condicao = "Carga adaptada (50 Ω)"

    # Identificação da descontinuidade.
    figura.add_annotation(
        x=distancia_falha,
        y=0.36,
        text=(
            f"<b>{descricao_condicao}</b>"
            f"<br>Posição: {distancia_falha:.2f} m"
        ),
        showarrow=False,
        font=dict(
            size=12,
            color=COR_DESTAQUE
        )
    )

    # --------------------------------------------------------
    # 5. DIREÇÃO DAS ONDAS
    # --------------------------------------------------------

    if distancia_falha > 0:

        # Onda incidente: fonte -> descontinuidade.
        figura.add_annotation(
            x=distancia_falha * 0.78,
            y=0.57,
            ax=distancia_falha * 0.20,
            ay=0.57,
            xref="x",
            yref="y",
            axref="x",
            ayref="y",
            text="",
            showarrow=True,
            arrowhead=3,
            arrowsize=1.3,
            arrowwidth=3,
            arrowcolor=COR_INCIDENTE
        )

        figura.add_annotation(
            x=distancia_falha * 0.49,
            y=0.73,
            text="<b>Onda incidente</b>",
            showarrow=False,
            font=dict(
                size=12,
                color=COR_INCIDENTE
            )
        )

        # Onda refletida: descontinuidade -> fonte.
        if coeficiente_reflexao != 0:

            figura.add_annotation(
                x=distancia_falha * 0.20,
                y=-0.57,
                ax=distancia_falha * 0.78,
                ay=-0.57,
                xref="x",
                yref="y",
                axref="x",
                ayref="y",
                text="",
                showarrow=True,
                arrowhead=3,
                arrowsize=1.3,
                arrowwidth=3,
                arrowcolor=COR_REFLETIDA
            )

            polaridade = (
                "positiva"
                if coeficiente_reflexao > 0
                else "invertida"
            )

            figura.add_annotation(
                x=distancia_falha * 0.49,
                y=-0.75,
                text=(
                    "<b>Onda refletida</b>"
                    f"<br>Polaridade {polaridade}"
                ),
                showarrow=False,
                font=dict(
                    size=12,
                    color=COR_REFLETIDA
                )
            )

    # --------------------------------------------------------
    # 6. CONFIGURAÇÃO DO GRÁFICO
    # --------------------------------------------------------

    figura.update_layout(
        title=dict(
            text=(
                "Modelo físico simplificado"
                f"<br><sup>Γ = {coeficiente_reflexao:+.2f}"
                " | Linha ideal, sem perdas</sup>"
            ),
            font=dict(size=17, color=COR_TEXTO)
        ),
        xaxis=dict(
            title="Posição ao longo do cabo (m)",
            range=[
                -margem * 1.1,
                comprimento_cabo * 1.05
            ],
            tickvals=[
                0,
                comprimento_cabo * 0.25,
                comprimento_cabo * 0.5,
                comprimento_cabo * 0.75,
                comprimento_cabo
            ],
            showgrid=True,
            gridcolor="rgba(148,163,184,0.15)",
            zeroline=False,
            color=COR_TEXTO
        ),
        yaxis=dict(
            range=[-1.05, 1.05],
            visible=False,
            fixedrange=True
        ),
        font=dict(color=COR_TEXTO),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        height=440,
        margin=dict(
            l=35,
            r=35,
            t=95,
            b=55
        ),
        showlegend=False
    )

    return figura
