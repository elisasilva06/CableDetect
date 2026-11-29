
"""
CableDetect — Visualização física do cabo.

Representa, de maneira didática, três etapas da
propagação de um pulso em uma linha ideal:
envio, reflexão e retorno.
"""

import plotly.graph_objects as go


def gerar_visualizacao_cabo(distancia, etapa):
    """Cria o esquema da linha para a etapa selecionada."""

    if distancia <= 0:
        raise ValueError("A distância deve ser positiva.")

    figura = go.Figure()

    cor_linha = "#94A3B8"
    cor_incidente = "#4F95FF"
    cor_refletida = "#FF6985"
    cor_terminacao = "#F4B942"

    # Fonte TDR à esquerda da linha.
    figura.add_shape(
        type="rect",
        x0=-0.23 * distancia,
        x1=-0.04 * distancia,
        y0=-0.35,
        y1=0.35,
        line=dict(color=cor_incidente, width=2),
        fillcolor="rgba(79,149,255,0.12)",
    )

    figura.add_annotation(
        x=-0.135 * distancia,
        y=0,
        text="<b>Fonte<br>TDR</b>",
        showarrow=False,
        font=dict(size=12, color="#DCE9FF"),
    )

    # Dois condutores da linha.
    for altura in (-0.14, 0.14):
        figura.add_shape(
            type="line",
            x0=0,
            x1=distancia,
            y0=altura,
            y1=altura,
            line=dict(color=cor_linha, width=4),
        )

    # Extremidade aberta ideal.
    for altura in (-0.14, 0.14):
        figura.add_trace(
            go.Scatter(
                x=[distancia],
                y=[altura],
                mode="markers",
                marker=dict(
                    size=12,
                    color="#141820",
                    line=dict(color=cor_terminacao, width=2),
                ),
                hoverinfo="skip",
                showlegend=False,
            )
        )

    figura.add_annotation(
        x=distancia,
        y=0.48,
        text=f"<b>Ponto refletor<br>{distancia:.2f} m</b>",
        showarrow=False,
        font=dict(color=cor_terminacao, size=12),
    )

    # O deslocamento do marcador é ilustrativo.
    # Cada etapa representa um momento distinto,
    # não uma animação em tempo real.
    if etapa == "1. Envio":
        posicao_pulso = 0.30 * distancia
        cor_pulso = cor_incidente
        texto = "Pulso incidente"
        destino = 0.53 * distancia
        direcao = "direita"

    elif etapa == "2. Reflexão":
        posicao_pulso = distancia
        cor_pulso = cor_terminacao
        texto = "Reflexão na extremidade"
        destino = distancia
        direcao = "parado"

    else:
        posicao_pulso = 0.40 * distancia
        cor_pulso = cor_refletida
        texto = "Pulso refletido"
        destino = 0.16 * distancia
        direcao = "esquerda"

    figura.add_trace(
        go.Scatter(
            x=[posicao_pulso],
            y=[0],
            mode="markers",
            marker=dict(
                size=19,
                color=cor_pulso,
                symbol="diamond",
                line=dict(color="white", width=1),
            ),
            name=texto,
            hovertemplate=texto + "<extra></extra>",
        )
    )

    if direcao != "parado":
        figura.add_annotation(
            x=destino,
            y=0,
            ax=posicao_pulso,
            ay=0,
            xref="x",
            yref="y",
            axref="x",
            ayref="y",
            text="",
            showarrow=True,
            arrowhead=3,
            arrowsize=1.5,
            arrowwidth=3,
            arrowcolor=cor_pulso,
        )

    figura.add_annotation(
        x=distancia / 2,
        y=-0.53,
        text=texto,
        showarrow=False,
        font=dict(size=13, color=cor_pulso),
    )

    figura.update_layout(
        height=350,
        margin=dict(l=15, r=15, t=55, b=30),
        showlegend=False,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        xaxis=dict(
            title="Posição ao longo do cabo (m)",
            range=[-0.28 * distancia, 1.15 * distancia],
            showgrid=True,
            zeroline=False,
            color="#A9B4C4",
        ),
        yaxis=dict(
            range=[-0.75, 0.85],
            visible=False,
            fixedrange=True,
        ),
    )

    return figura
