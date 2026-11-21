
# CableDetect — Simulador de Detecção de Falhas em Cabos

O **CableDetect** é uma aplicação computacional desenvolvida para a disciplina de Engenharia Eletromagnética, com foco no estudo de linhas de transmissão e na simulação de reflexões de ondas utilizando a técnica de Reflectometria no Domínio do Tempo (*Time Domain Reflectometry* — TDR).

O projeto tem finalidade acadêmica e didática. Por meio de uma interface web, permite configurar parâmetros de uma linha de transmissão, simular diferentes condições elétricas e visualizar o comportamento dos sinais incidentes e refletidos.

A aplicação foi desenvolvida em Python, utilizando Streamlit para a interface, NumPy para o processamento numérico e Plotly para a visualização gráfica.

## 1. Objetivo

Desenvolver um simulador que permita compreender o comportamento de ondas em linhas de transmissão e demonstrar como a reflexão de um sinal pode ser utilizada para estimar a posição de uma descontinuidade de impedância.

### Objetivos específicos

- Simular a propagação de pulsos em linhas de transmissão idealizadas.
- Representar reflexões provocadas por descontinuidades de impedância.
- Demonstrar os comportamentos de circuito aberto, curto-circuito e carga adaptada.
- Calcular o coeficiente de reflexão.
- Determinar o tempo teórico de retorno do sinal.
- Estimar a distância até a descontinuidade.
- Apresentar gráficos dos sinais incidente, refletido e resultante.
- Representar visualmente a estrutura simplificada da linha de transmissão.

## 2. Fundamentação teórica

### 2.1. Linhas de transmissão

Linhas de transmissão são estruturas utilizadas para transportar sinais eletromagnéticos ou energia elétrica entre diferentes pontos de um sistema.

Seu comportamento depende de parâmetros distribuídos, como resistência, indutância, capacitância e condutância por unidade de comprimento.

No CableDetect, é utilizado um modelo idealizado, com velocidade de propagação constante e sem perdas distribuídas.

### 2.2. Reflectometria no Domínio do Tempo (TDR)

A Reflectometria no Domínio do Tempo é uma técnica utilizada para analisar linhas de transmissão por meio da observação de sinais refletidos.

Seu princípio consiste em enviar um sinal pela linha e analisar possíveis reflexões provocadas por descontinuidades de impedância.

A partir do tempo de ida e volta da onda e da velocidade de propagação, é possível estimar a distância até o ponto de reflexão.

O CableDetect utiliza esse princípio para realizar simulações computacionais, sem conexão com equipamentos físicos de medição.

### 2.3. Coeficiente de reflexão

O coeficiente de reflexão representa a relação entre a amplitude da onda refletida e a amplitude da onda incidente em uma descontinuidade.

Para cargas resistivas reais, é calculado por:

\[
\Gamma = \frac{Z_L-Z_0}{Z_L+Z_0}
\]

Onde:

- \(\Gamma\): coeficiente de reflexão;
- \(Z_L\): impedância da carga;
- \(Z_0\): impedância característica da linha.

O simulador utiliza uma impedância característica fixa de 50 Ω.

As condições disponíveis são:

| Condição | Impedância da carga | Coeficiente de reflexão |
|---|---|---|
| Circuito aberto | Infinita | +1 |
| Curto-circuito | 0 Ω | -1 |
| Carga adaptada | 50 Ω | 0 |

No circuito aberto ideal, a reflexão ocorre sem inversão de polaridade.

No curto-circuito ideal, a onda refletida apresenta polaridade invertida.

Na carga adaptada, não existe reflexão na terminação considerada.

### 2.4. Tempo de retorno

O tempo de retorno corresponde ao intervalo necessário para a onda percorrer a distância até a descontinuidade e retornar à origem.

A expressão utilizada é:

\[
\Delta t = \frac{2d}{v}
\]

Onde:

- \(\Delta t\): tempo de ida e volta, em segundos;
- \(d\): distância até a descontinuidade, em metros;
- \(v\): velocidade de propagação, em metros por segundo.

O fator 2 corresponde ao percurso de ida e volta.

### 2.5. Estimativa da distância

A distância até a descontinuidade pode ser determinada por:

\[
d = \frac{v\Delta t}{2}
\]

No CableDetect, o tempo de retorno é calculado teoricamente a partir dos parâmetros configurados. Portanto, a distância apresentada não corresponde a uma medição experimental independente.

Quando o coeficiente de reflexão é zero, a interface não apresenta uma distância estimada por TDR, pois não existe sinal refletido que permita identificar o ponto.

### 2.6. Velocidade de propagação

Para uma linha de transmissão ideal e sem perdas, a velocidade de propagação pode ser calculada por:

\[
v = \frac{1}{\sqrt{L'C'}}
\]

Onde:

- \(L'\): indutância por unidade de comprimento (H/m);
- \(C'\): capacitância por unidade de comprimento (F/m).

O módulo `calculos.py` contém uma função para esse cálculo.

Na interface atual, entretanto, a velocidade é informada diretamente pelo usuário, com valor padrão de:

\[
v = 2 \times 10^8 \text{ m/s}
\]

## 3. Tecnologias utilizadas

| Tecnologia | Aplicação |
|---|---|
| Python | Implementação dos cálculos e lógica do simulador |
| Streamlit | Construção da interface web |
| NumPy | Operações numéricas e geração dos sinais |
| Plotly | Construção dos gráficos e esquemas visuais |
| Visual Studio Code | Ambiente de desenvolvimento |

O projeto utiliza um ambiente virtual Python (`.venv`) para organizar suas dependências.

## 4. Estrutura do projeto

```text
CableDetect/
│
├── app.py
├── calculos.py
├── simulacao.py
├── visualizacao_linha.py
├── requirements.txt
├── README.md
│
└── .venv/
```

### 4.1. app.py

Arquivo principal da aplicação.

Responsável por:

- Configurar a interface Streamlit.
- Receber os parâmetros informados pelo usuário.
- Validar a posição da descontinuidade.
- Determinar a impedância da carga.
- Executar as funções de cálculo.
- Solicitar a geração dos sinais.
- Apresentar os resultados numéricos.
- Exibir o gráfico temporal e o esquema da linha.

### 4.2. calculos.py

Módulo responsável pelos cálculos físicos.

Contém as funções:

- `calcular_velocidade()`
- `calcular_coeficiente_reflexao()`
- `calcular_tempo_retorno()`
- `calcular_distancia()`

As funções possuem validações básicas dos parâmetros físicos utilizados.

### 4.3. simulacao.py

Módulo responsável pela geração dos sinais TDR e pela construção do gráfico temporal.

Principais funções:

- `gerar_sinais_tdr()`
- `gerar_grafico_sinais()`

A simulação utiliza pulsos gaussianos para representar os sinais incidente e refletido.

O sinal resultante é calculado pela soma dos dois pulsos:

\[
s(t) = s_i(t) + s_r(t)
\]

A amplitude e a polaridade do sinal refletido dependem do coeficiente de reflexão.

### 4.4. visualizacao_linha.py

Módulo responsável pela representação física simplificada da linha de transmissão.

Sua função principal é:

- `gerar_esquema_linha()`

O esquema apresenta:

- Fonte geradora TDR;
- Dois condutores representativos;
- Posição da descontinuidade;
- Condição elétrica selecionada;
- Direção da onda incidente;
- Direção e polaridade da onda refletida, quando existente;
- Trecho nominal não modelado, quando aplicável.

Atualmente, a representação é estática. As setas indicam os sentidos de propagação, não a posição instantânea dos pulsos.

## 5. Funcionalidades implementadas

### 5.1. Configuração da linha

A interface permite informar:

- Comprimento total nominal do cabo, em metros;
- Posição da descontinuidade, em metros;
- Velocidade de propagação, em m/s;
- Condição elétrica: circuito aberto, curto-circuito ou carga adaptada.

A aplicação verifica se a posição configurada não ultrapassa o comprimento nominal informado.

### 5.2. Simulação dos sinais

O sistema gera:

- Pulso incidente;
- Pulso refletido, quando existe reflexão;
- Sinal resultante da combinação dos pulsos.

Os sinais são representados em função do tempo, utilizando microssegundos no eixo horizontal e amplitude normalizada no eixo vertical.

### 5.3. Resultados numéricos

Quando existe reflexão, são apresentados:

- Tempo de retorno;
- Distância estimada;
- Coeficiente de reflexão;
- Condição simulada.

Quando não existe reflexão, o sistema informa a ausência do sinal refletido e não apresenta uma distância detectada.

### 5.4. Representação da linha

O esquema visual apresenta os elementos físicos simplificados da simulação.

Para cada condição:

**Circuito aberto:** apresenta extremidades sem conexão elétrica e uma onda refletida com polaridade positiva.

**Curto-circuito:** apresenta uma conexão elétrica entre os condutores e uma onda refletida com polaridade invertida.

**Carga adaptada:** apresenta uma resistência equivalente de 50 Ω e ausência de onda refletida.

O trecho entre a posição configurada e o comprimento nominal, quando existente, é apresentado como não modelado.

## 6. Instalação e execução

### 6.1. Pré-requisitos

É necessário possuir:

- Python instalado;
- Terminal ou PowerShell;
- As dependências especificadas em `requirements.txt`.

### 6.2. Criar o ambiente virtual

Abra o terminal na pasta do projeto e execute:

```powershell
python -m venv .venv
```

### 6.3. Ativar o ambiente virtual

No Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 6.4. Instalar as dependências

Execute:

```powershell
python -m pip install -r requirements.txt
```

### 6.5. Iniciar a aplicação

Execute:

```powershell
streamlit run app.py
```

O Streamlit disponibilizará um endereço local para acessar a interface pelo navegador.

Para encerrar a aplicação, utilize `Ctrl + C` no terminal.

## 7. Utilização do simulador

1. Abra a interface do CableDetect.
2. Informe o comprimento nominal do cabo.
3. Configure a posição da descontinuidade.
4. Defina a velocidade de propagação.
5. Selecione a condição elétrica desejada.
6. Clique em **Executar simulação**.
7. Observe os resultados numéricos.
8. Analise o gráfico temporal.
9. Examine o esquema da linha de transmissão.

A configuração pode ser modificada para comparar diferentes condições.

## 8. Cenários de teste

Os três cenários principais foram verificados visualmente durante o desenvolvimento.

### 8.1. Circuito aberto

Parâmetros utilizados:

- Comprimento nominal: 100 m;
- Descontinuidade: 50 m;
- Velocidade: \(2 \times 10^8\) m/s;
- Condição: circuito aberto.

Resultados observados:

- Coeficiente de reflexão: +1,00;
- Tempo de retorno: 0,5000 µs;
- Distância estimada: 50,00 m;
- Pulso refletido positivo.

### 8.2. Curto-circuito

Parâmetros utilizados:

- Comprimento nominal: 80 m;
- Descontinuidade: 60 m;
- Velocidade: \(2,30 \times 10^8\) m/s;
- Condição: curto-circuito.

Resultados observados:

- Coeficiente de reflexão: -1,00;
- Tempo de retorno: aproximadamente 0,5217 µs;
- Distância estimada: 60,00 m;
- Pulso refletido com polaridade invertida.

### 8.3. Carga adaptada

Parâmetros utilizados:

- Comprimento nominal: 80 m;
- Posição configurada: 60 m;
- Velocidade: \(2,30 \times 10^8\) m/s;
- Condição: carga adaptada.

Resultados observados:

- Coeficiente de reflexão: 0,00;
- Ausência de reflexão;
- Distância não apresentada;
- Apenas o pulso incidente no gráfico temporal;
- Representação da carga de 50 Ω no esquema.

Os testes foram conferidos por meio dos resultados exibidos na interface. Não constituem uma validação experimental com equipamentos reais.

## 9. Limitações do modelo

O CableDetect é um simulador didático e utiliza simplificações.

O modelo atual considera:

- Uma linha idealizada e sem perdas;
- Velocidade de propagação constante;
- Impedância característica fixa de 50 Ω;
- Uma única descontinuidade modelada;
- Ausência de ruído;
- Ausência de atenuação;
- Pulsos gaussianos;
- Terminações ideais;
- Ausência de reflexões múltiplas.

O comprimento nominal e a posição configurada podem ser diferentes. Na representação atual, a posição da descontinuidade é tratada como o término do trecho efetivamente analisado.

A região restante é mostrada apenas como referência, sem simulação da propagação nesse trecho.

A posição estimada é obtida pelo cálculo teórico do tempo de ida e volta. O sistema não realiza aquisição de sinais reais nem identificação automática de reflexões a partir de medições.

A função de cálculo da velocidade a partir dos parâmetros distribuídos está implementada, mas ainda não está integrada à configuração pela interface.

## 10. Melhorias planejadas

As próximas etapas previstas incluem:

- Animação do deslocamento do pulso incidente ao longo da linha;
- Representação dinâmica da reflexão e do retorno do sinal;
- Integração da animação aos parâmetros configurados;
- Ampliação dos recursos didáticos da interface;
- Implementação de testes automatizados.

Essas funcionalidades ainda não estão implementadas na versão documentada.

## 11. Considerações finais

O CableDetect reúne cálculos de linhas de transmissão, geração computacional de sinais e recursos de visualização em uma aplicação web didática.

O simulador permite comparar diferentes condições elétricas e observar como a relação entre a impedância característica e a impedância da carga influencia a reflexão das ondas.

A aplicação não substitui um equipamento TDR real. Seu propósito é apoiar o estudo dos princípios físicos envolvidos na propagação de sinais e na estimativa teórica de distâncias a descontinuidades.

## 12. Contexto acadêmico

**Projeto:** CableDetect — Simulador de Detecção de Falhas em Cabos

**Área:** Engenharia Eletromagnética

**Tema:** Linhas de Transmissão

**Natureza:** Aplicação computacional didática

**Instituição:** Universidade Estadual do Maranhão (UEMA)
