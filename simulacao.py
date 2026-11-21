
"""
simulacao.py

Módulo responsável pela geração dos sinais utilizados
na simulação de Reflectometria no Domínio do Tempo (TDR).

O módulo gera:
    - Pulso incidente;
    - Pulso refletido;
    - Sinal resultante da combinação dos dois pulsos.

O modelo inicial considera uma linha ideal, sem atenuação,
com uma única descontinuidade de impedância.
"""

import numpy as np
import plotly.graph_objects as go

from calculos import calcular_tempo_retorno


def gerar_sinais_tdr(
    distancia_falha,
    velocidade,
    coeficiente_reflexao,
    num_pontos=2000,
    largura_pulso=0.1e-6
):
    """
    Gera os sinais incidentes e refletidos de uma simulação TDR.

    Parâmetros:
        distancia_falha (float): Distância até a falha, em metros.
        velocidade (float): Velocidade de propagação, em m/s.
        coeficiente_reflexao (float): Coeficiente de reflexão Gamma.
        num_pontos (int): Quantidade de amostras do sinal.
        largura_pulso (float): Largura do pulso, em segundos.

    Retorna:
        dict: Dicionário contendo os tempos e os sinais gerados.
    """

    # --------------------------------------------------------
    # 1. VALIDAÇÃO DOS PARÂMETROS
    # --------------------------------------------------------

    if distancia_falha < 0:
        raise ValueError("A distância da falha não pode ser negativa.")

    if velocidade <= 0:
        raise ValueError("A velocidade deve ser maior que zero.")

    if not -1 <= coeficiente_reflexao <= 1:
        raise ValueError("O coeficiente de reflexão deve estar entre -1 e 1.")

    if num_pontos < 2:
        raise ValueError("A simulação precisa de pelo menos dois pontos.")

    if largura_pulso <= 0:
        raise ValueError("A largura do pulso deve ser maior que zero.")

    # --------------------------------------------------------
    # 2. CÁLCULO DO TEMPO DE RETORNO
    # --------------------------------------------------------

    tempo_retorno = calcular_tempo_retorno(
        distancia_falha,
        velocidade
    )

    # --------------------------------------------------------
    # 3. CONFIGURAÇÃO DO EIXO DE TEMPO
    # --------------------------------------------------------

    # O pulso incidente começa centralizado em 1 microssegundo.
    tempo_inicio_pulso = 1e-6

    # A duração considera o retorno do sinal e uma margem
    # para visualizar o formato completo dos pulsos.
    duracao_total = (
        tempo_inicio_pulso
        + tempo_retorno
        + 5 * largura_pulso
    )

    tempo = np.linspace(0, duracao_total, num_pontos)

    # --------------------------------------------------------
    # 4. GERAÇÃO DO PULSO INCIDENTE
    # --------------------------------------------------------

    # Função gaussiana para representar o pulso enviado ao cabo.
    pulso_incidente = np.exp(
        -((tempo - tempo_inicio_pulso) ** 2)
        / (2 * largura_pulso ** 2)
    )

    # --------------------------------------------------------
    # 5. GERAÇÃO DO PULSO REFLETIDO
    # --------------------------------------------------------

    # O pulso refletido retorna após o tempo de ida e volta.
    tempo_retorno_pulso = tempo_inicio_pulso + tempo_retorno

    pulso_refletido = coeficiente_reflexao * np.exp(
        -((tempo - tempo_retorno_pulso) ** 2)
        / (2 * largura_pulso ** 2)
    )

    # --------------------------------------------------------
    # 6. COMBINAÇÃO DOS SINAIS
    # --------------------------------------------------------

    sinal_resultante = pulso_incidente + pulso_refletido

    # --------------------------------------------------------
    # 7. RETORNO DOS RESULTADOS
    # --------------------------------------------------------

    return {
        "tempo": tempo,
        "pulso_incidente": pulso_incidente,
        "pulso_refletido": pulso_refletido,
        "sinal_resultante": sinal_resultante,
        "tempo_retorno": tempo_retorno
    }


def gerar_grafico_sinais(resultado):
    """
    Cria um gráfico interativo dos sinais da simulação TDR.

    Quando não existe reflexão, apresenta somente o pulso
    incidente. Caso contrário, apresenta os três sinais.

    Parâmetros:
        resultado (dict): Dicionário retornado pela função
        gerar_sinais_tdr().

    Retorna:
        plotly.graph_objects.Figure: Gráfico dos sinais.
    """

    # Recupera os dados produzidos pela simulação.
    tempo = resultado["tempo"]
    pulso_incidente = resultado["pulso_incidente"]
    pulso_refletido = resultado["pulso_refletido"]
    sinal_resultante = resultado["sinal_resultante"]

    # Converte o tempo de segundos para microssegundos.
    tempo_microssegundos = tempo * 1e6

    # Cria a estrutura do gráfico.
    figura = go.Figure()

    # O pulso incidente sempre está presente na simulação.
    figura.add_trace(
        go.Scatter(
            x=tempo_microssegundos,
            y=pulso_incidente,
            mode="lines",
            name="Pulso incidente"
        )
    )

    # Verifica se existe uma reflexão com amplitude significativa.
    existe_reflexao = not np.allclose(
        pulso_refletido,
        0.0
    )

    # Adiciona as demais curvas somente quando existe reflexão.
    if existe_reflexao:

        figura.add_trace(
            go.Scatter(
                x=tempo_microssegundos,
                y=pulso_refletido,
                mode="lines",
                name="Pulso refletido"
            )
        )

        figura.add_trace(
            go.Scatter(
                x=tempo_microssegundos,
                y=sinal_resultante,
                mode="lines",
                name="Sinal resultante"
            )
        )

    # Personaliza o layout do gráfico.
    figura.update_layout(
        title="Simulação de Reflexão de Ondas - CableDetect",
        xaxis_title="Tempo (µs)",
        yaxis_title="Amplitude normalizada",
        template="plotly_white",
        hovermode="x unified",
        legend_title="Sinais",
        margin=dict(l=60, r=30, t=70, b=60)
    )

    return figura
