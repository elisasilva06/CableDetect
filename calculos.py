
"""
calculos.py

Módulo responsável pelos cálculos físicos do CableDetect.

Este módulo reúne as equações matemáticas utilizadas na simulação
de linhas de transmissão e na localização de falhas por TDR
(Time Domain Reflectometry).

Grandezas utilizadas:
    - Distância: metros (m)
    - Tempo: segundos (s)
    - Velocidade: metros por segundo (m/s)
    - Indutância por unidade de comprimento: henry por metro (H/m)
    - Capacitância por unidade de comprimento: farad por metro (F/m)
    - Impedância: ohms (Ω)
"""

import math


# ============================================================
# CONSTANTES DO PROJETO
# ============================================================

# Velocidade de propagação adotada como referência para o modelo.
# Esse valor poderá ser alterado nas configurações da simulação.
VELOCIDADE_PROPAGACAO_PADRAO = 2e8


# ============================================================
# 1. VELOCIDADE DE PROPAGAÇÃO
# ============================================================

def calcular_velocidade(indutancia, capacitancia):
    """
    Calcula a velocidade de propagação em uma linha ideal sem perdas.

    Parâmetros:
        indutancia (float): Indutância por unidade de comprimento (H/m).
        capacitancia (float): Capacitância por unidade de comprimento (F/m).

    Retorna:
        float: Velocidade de propagação em metros por segundo (m/s).

    Fórmula:
        v = 1 / sqrt(L' * C')
    """

    # Indutância e capacitância devem ser positivas.
    if indutancia <= 0 or capacitancia <= 0:
        raise ValueError(
            "Indutância e capacitância devem ser maiores que zero."
        )

    # Calcula a velocidade de propagação da onda.
    velocidade = 1 / math.sqrt(indutancia * capacitancia)

    return velocidade


# ============================================================
# 2. COEFICIENTE DE REFLEXÃO
# ============================================================

def calcular_coeficiente_reflexao(impedancia_carga, impedancia_caracteristica):
    """
    Calcula o coeficiente de reflexão na terminação da linha.

    Parâmetros:
        impedancia_carga (float): Impedância da carga em ohms (Ω).
        impedancia_caracteristica (float): Impedância característica
        da linha em ohms (Ω).

    Retorna:
        float: Coeficiente de reflexão (Gamma).

    Fórmula:
        Γ = (ZL - Z0) / (ZL + Z0)

    Casos especiais:
        - Circuito aberto: Γ = +1.
        - Curto-circuito: Γ = -1.
        - Carga adaptada: Γ = 0.
    """

    # A impedância característica precisa ser positiva.
    if impedancia_caracteristica <= 0:
        raise ValueError(
            "A impedância característica deve ser maior que zero."
        )

    # A carga pode ser zero (curto) ou infinita (aberto).
    if impedancia_carga < 0 or math.isnan(impedancia_carga):
        raise ValueError(
            "A impedância da carga não pode ser negativa ou inválida."
        )

    # Circuito aberto: toda a onda incidente é refletida
    # com a mesma polaridade.
    if math.isinf(impedancia_carga):
        return 1.0

    # Aplica a equação do coeficiente de reflexão.
    coeficiente = (
        (impedancia_carga - impedancia_caracteristica)
        / (impedancia_carga + impedancia_caracteristica)
    )

    return coeficiente


# ============================================================
# 3. TEMPO DE RETORNO
# ============================================================

def calcular_tempo_retorno(distancia, velocidade):
    """
    Calcula o tempo total de ida e volta do pulso refletido.

    Parâmetros:
        distancia (float): Distância até a falha em metros (m).
        velocidade (float): Velocidade de propagação em m/s.

    Retorna:
        float: Tempo de ida e volta em segundos (s).

    Fórmula:
        Δt = (2 * d) / v
    """

    # Valida os parâmetros físicos.
    if distancia < 0:
        raise ValueError("A distância não pode ser negativa.")

    if velocidade <= 0:
        raise ValueError("A velocidade deve ser maior que zero.")

    # O sinal percorre a distância duas vezes.
    tempo = (2 * distancia) / velocidade

    return tempo


# ============================================================
# 4. CÁLCULO DA DISTÂNCIA ATÉ A FALHA
# ============================================================

def calcular_distancia(velocidade, tempo):
    """
    Estima a distância até a falha utilizando o tempo de retorno.

    Parâmetros:
        velocidade (float): Velocidade de propagação em m/s.
        tempo (float): Tempo total de ida e volta em segundos (s).

    Retorna:
        float: Distância estimada até a falha em metros (m).

    Fórmula:
        d = (v * Δt) / 2
    """

    # Valida os parâmetros recebidos.
    if velocidade <= 0:
        raise ValueError("A velocidade deve ser maior que zero.")

    if tempo < 0:
        raise ValueError("O tempo não pode ser negativo.")

    # Calcula a distância considerando o percurso de ida e volta.
    distancia = (velocidade * tempo) / 2

    return distancia
