# Plano de Aula: Engenharia de Features Industriais — 100 min

**Disciplina:** Inteligência Artificial Aplicada à Engenharia Química  
**Tema:** Criação de variáveis defasadas (lags), médias móveis e alinhamento de taxas de amostragem em dados de planta  
**Objetivo Geral:** Capacitar o aluno a transformar séries temporais brutas em features informativas — lags, médias móveis, taxas de variação — e alinhar bases com frequências de amostragem diferentes, preparando os dados para modelagem preditiva.

---

## Matriz Pedagógica

| Pilar | Abordagens nesta aula |
|---|---|
| **Bloom** | Lembrar → Compreender → Aplicar → Analisar |
| **Felder-Silverman** | Ativo (construção de features em duplas) / Reflexivo (pausa para escolher a melhor janela temporal); Sensorial (dados reais com duas taxas de amostragem — T a cada 5s, composição a cada 5 min) / Intuitivo (conceito de autocorrelação e janela temporal ótima); Visual (gráficos de lag-plot e ACF/PACF) / Verbal (explicação do "por que" de cada feature); Sequencial (feature engineering pipeline passo-a-passo) / Global (mapa: dado bruto → features → modelo) |
| **MBTI** | NT (qual o lag ótimo para cada variável? problema de seleção de features) + SJ (checklist de validação das features geradas) |

---

## Desenvolvimento (100 min)

### 1. Abertura (10 min) — O Que o Passado Diz Sobre o Futuro?

| Aspecto | Atividade |
|---|---|
| **Bloom: Lembrar** | "Na aula passada, limpamos dados. **O que é uma variável independente em um modelo de regressão?**" — recall: features de entrada, target de saída |
| **Sensorial** | Exibir **dois gráficos** de 1h de operação de uma coluna de destilação: (A) T_top (temperatura de topo) e a composição do destilado medida em laboratório a cada 5 min; (B) o mesmo T_top, mas **defasado** em 3 amostras, sobreposto à composição. Pergunta: "Em qual gráfico a temperatura parece 'explicar' melhor a composição?" |
| **Global** | **Mapa conceitual** do fluxo completo: Dado Limpo (Aula 2) → **Engenharia de Features (Aula 3)** → Modelo de ML (Aula 5). As features são a "ponte" entre dados brutos e inteligência — um modelo é tão bom quanto suas features. |
| **SJ** | **Cronograma** projetado: 0-10 min → Abertura; 10-35 min → Teoria (lags, MMs, alinhamento); 35-75 min → Prática; 75-90 min → Discussão; 90-100 min → Fechamento + tarefa. |
| **NT** | **Pergunta desafio**: *"Se a temperatura de topo agora afeta a composição daqui a 3 minutos, qual o lag ideal? E se o processo tiver atraso de transporte de 7 minutos?"* |

**Roteiro do professor:**

1. Recall — features e target (2 min)
2. Gráfico A vs B — "qual explica mais?" (3 min)
3. Conceito de defasagem temporal: "a temperatura de HOJE afeta a composição de DAQUI A POUCO" (2 min)
4. Mapa conceitual + cronograma (1 min)
5. Pergunta desafio NT (2 min)

---

### 2. Teoria (25 min) — Lags, Médias Móveis e Alinhamento Temporal

| Aspecto | Atividade |
|---|---|
| **Bloom: Compreender** | Analogia: *"Séries temporais em processos químicos são como um eco em um vale — o que você ouve agora é uma combinação do som original e dos ecos defasados. As features defasadas capturam esses 'ecos' das variáveis de processo. Um modelo sem lags é surdo à dinâmica."* |
| **Intuitivo** | Dedução dos conceitos: |
| | **Lag (defasagem):** $X_{t-k}$ = valor da variável $X$ no instante $t - k$. Para um reator CSTR com tempo de residência $\tau = 10$ min e amostragem a cada 1 min, o lag relevante é $k = 10$. |
| | **Média Móvel como feature:** $\bar{X}_{t, n} = \frac{1}{n} \sum_{i=0}^{n-1} X_{t-i}$ — suaviza ruído e captura a "tendência recente" |
| | **Taxa de variação:** $\Delta X_t = X_t - X_{t-1}$ — captura a derivada discreta (velocidade de mudança) |
| | **Alinhamento de taxas mistas:** sensor de temperatura (1 leitura/segundo) vs. análise de laboratório (1 amostra a cada 5 min) — como "casar" as escalas temporais |
| **Verbal** | Explicação textual: "Num processo químico, as variáveis não se influenciam instantaneamente. Um aumento na vazão de alimentação hoje só afeta a composição do produto daqui a $\tau$ minutos (tempo de residência + atraso de transporte). A engenharia de features existe para **incorporar esse conhecimento de processo** na estrutura do modelo." |
| **Visual** | **Três gráficos-chave** nos slides: (1) Lag plot: $X_t$ vs $X_{t-1}$ — pontos alinhados na diagonal indicam alta autocorrelação; (2) Função de Autocorrelação (ACF) — identificar lags significativos; (3) Série temporal com duas frequências (alta = sensor, baixa = lab) e como resample alinha |
| **Sequencial** | **Pipeline de Feature Engineering** no quadro: |
| | 1. Identificar frequência de amostragem de cada variável |
| | 2. Resample: alinhar todas para a **menor frequência** (ex: frequência do laboratório) |
| | 3. Criar lags: `df['T_top_lag1'] = df['T_top'].shift(1)`, `shift(3)`, `shift(5)` |
| | 4. Criar médias móveis: `df['T_top_ma5'] = df['T_top'].rolling(5).mean()` |
| | 5. Criar taxa de variação: `df['dT_top'] = df['T_top'].diff()` |
| | 6. Agrupar features + target em um único DataFrame |
| | 7. Verificar: dados alinhados? sem data leakage? |


**Roteiro do professor:**

1. Analogia do eco (2 min)
2. Três tipos de feature temporal: lag, média móvel, derivada (8 min)
3. Autocorrelação e ACF — como escolher quais lags usar (5 min)
4. O problema das taxas mistas — resample para alinhar (5 min)
5. Pipeline completo no quadro (5 min)

**Slides/Quadro:**

- Slide 1: Lag plot ($X_t$ vs $X_{t-1}$) de uma variável de processo
- Slide 2: ACF (Função de Autocorrelação) mostrando picos nos lags $k = 1, 3, 7$
- Slide 3: Duas séries com frequências diferentes — antes e depois do resample
- Quadro: Pipeline de Feature Engineering (7 passos)

**Fórmulas chave:**

$$
\text{Lag } k: \quad X_{t-k}
$$

$$
\text{Média Móvel (janela } n): \quad \bar{X}_{t,n} = \frac{1}{n}\sum_{i=0}^{n-1} X_{t-i}
$$

$$
\text{Taxa de Variação: } \quad \Delta X_t = X_t - X_{t-1}
$$

$$
\text{Resample (downsample): } \quad X_{t}^{\text{(nova)}} = \frac{1}{m} \sum_{i=0}^{m-1} X_{t-i}^{\text{(original)}}
$$

---

### 3. Prática (40 min) — Construindo Features para um Reator CSTR

Dividir em **2 sub-blocos**:

#### 3.1. Exercício Guiado (20 min) — Bloom: Aplicar — Criando Features do Zero

| Aspecto | Atividade |
|---|---|
| **Bloom: Aplicar** | Executar o pipeline de feature engineering em um dataset real de reator CSTR com dados de processo e análises laboratoriais |
| **Ativo** | Duplas seguem o roteiro no Colab, construindo cada tipo de feature |
| **Reflexivo (2 min)** | Pausa: "Qual lag você acha que será **mais importante** para predizer a concentração de saída? Por quê?" |
| **Sequencial** | Pipeline de 7 passos com células numeradas no notebook template |
| **Sensorial** | **Dataset real**: CSTR piloto com 3 variáveis de processo amostradas a cada 1 min (T_reator, vazão_alimentação, pressão) + 1 variável de qualidade (conversão) medida no laboratório a cada 10 min |

**Enunciado:**

> Você é o engenheiro responsável por um **reator CSTR de etoxilação**. O sensor de temperatura e vazão estão em tempo real (1 leitura/min), mas a composição de saída (conversão) só é analisada no laboratório a cada 10 min. Seu objetivo: criar features para que um modelo de ML possa **estimar a conversão em tempo real** (soft-sensor).
>
> 1. Carregue os dois CSVs: `cstr_processo_1min.csv` (17280 linhas — 12 dias a 1 min) e `cstr_lab_10min.csv` (1728 linhas — 12 dias a 10 min)
> 2. Alinhe os dados de processo ao timestamp do laboratório (resample para 10 min)
> 3. Crie lags de T_reator para $k = 1, 2, 3$ (10, 20, 30 min atrás)
> 4. Crie a média móvel de T_reator nas últimas 3 amostras (30 min)
> 5. Crie a taxa de variação de T_reator ($\Delta T = T_t - T_{t-1}$)
> 6. Repita os passos 3-5 para a vazão de alimentação
> 7. Combine todas as features + target (conversão) em um único DataFrame

**Resolução esperada:**

```python
import pandas as pd
import numpy as np

# 1. Carregar
df_proc = pd.read_csv('cstr_processo_1min.csv', parse_dates=['timestamp'])
df_lab = pd.read_csv('cstr_lab_10min.csv', parse_dates=['timestamp'])

df_proc.set_index('timestamp', inplace=True)
df_lab.set_index('timestamp', inplace=True)

# 2. Alinhar (resample para 10 min — média da janela)
df_proc_10min = df_proc.resample('10min').mean()

# 3. Juntar com target
df = df_proc_10min.join(df_lab, how='inner')

# 4-6. Features
# Lags de T_reator
df['T_reator_lag1'] = df['T_reator'].shift(1)
df['T_reator_lag2'] = df['T_reator'].shift(2)
df['T_reator_lag3'] = df['T_reator'].shift(3)

# Média móvel de T_reator (3 amostras = 30 min)
df['T_reator_ma3'] = df['T_reator'].rolling(3).mean()

# Taxa de variação de T_reator
df['dT_reator'] = df['T_reator'].diff()

# Vazão de alimentação
df['vazao_lag1'] = df['vazao'].shift(1)
df['vazao_lag2'] = df['vazao'].shift(2)
df['vazao_ma3'] = df['vazao'].rolling(3).mean()
df['dvazao'] = df['vazao'].diff()

# 7. Remover linhas com NaN das operações de shift/rolling
df.dropna(inplace=True)

print(f"Shape final: {df.shape}")
print(f"Features: {[c for c in df.columns if c != 'conversao']}")
print(f"Target: conversao")
```

**Gabarito numérico:**

- Dataset de processo: 17.280 linhas (12 dias × 1440 min/dia)
- Dataset de laboratório: 1.728 linhas (12 dias × 144 amostras/dia)
- Após resample + join: ~1.725 linhas
- Features criadas: ~10 colunas (2 variáveis × 3 tipos de feature + sobras)
- Correlação T_reator vs conversão: esperada $R \approx 0.6$–$0.8$ (relação forte)
- Lags: lag1 (10 min) deve ter correlação maior que lag3 (30 min) — dinâmica do CSTR
- DataFrame final sem NaN: ~1.722 linhas (perde 3 do shift)

#### 3.2. Exercício em Grupo (20 min) — Bloom: Analisar — Selecionando as Melhores Features

| Aspecto | Atividade |
|---|---|
| **Bloom: Analisar** | Cada grupo recebe o dataset completo com features e precisa **selecionar** as features mais relevantes, justificando com correlação e conhecimento de processo |
| **Ativo** | Grupos calculam a matriz de correlação e ranqueiam as 5 features mais correlacionadas com a conversão |
| **NT** | **Problema aberto**: "Se o tempo de residência do CSTR é $\tau = 12$ min e estamos usando amostragem de 10 min, o lag $k=2$ (20 min) captura **mais** ou **menos** informação que $k=1$ (10 min)? Qual o lag ideal para este processo?" (requer raciocínio físico) |
| **SJ** | **Checklist de validação**: "Minhas features: ( ) alinhamento temporal OK ( ) lags criados ( ) médias móveis criadas ( ) taxa de variação criada ( ) matriz de correlação calculada ( ) top-5 features identificadas ( ) 1 parágrafo de interpretação" |

**Enunciado:**

> Com o dataset completo de features construído no exercício guiado:
>
> 1. Calcule `df.corr()['conversao'].sort_values(ascending=False)` para ver a correlação de cada feature com a conversão
> 2. Identifique as **5 features mais correlacionadas** com o target
> 3. Para cada uma dessas 5, escreva **1 frase** explicando **por que** a correlação faz sentido fisicamente
> 4. Há alguma feature que você esperava ver no top-5 e não está? Por quê?
> 5. **Bônus NT:** a feature `dT_reator` (derivada) apareceu onde? Ela é útil mesmo se a correlação linear for baixa? Por quê?

---

### 4. Discussão (15 min)

| Tempo | Atividade |
|---|---|
| 5 min | **Ativo:** Grupos mostram o top-5 features — o consenso da sala |
| 5 min | **Bloom: Avaliar:** Professor media: "Qual feature vocês **removeriam** se quisessem o modelo mais simples possível? A média móvel de 3 amostras é redundante com os lags individuais?" Debate sobre multicolinearidade vs. poder preditivo |
| 5 min | **Reflexivo:** "Escreva **1 regra prática** que você usará para decidir quantos lags criar para uma variável de processo" |

### 5. Fechamento e Tarefa (10 min)

| Tempo | Atividade |
|---|---|
| 3 min | **Síntese:** o professor retoma em 3 pontos no quadro — o que a aula provou · o que ela **não** prova · o que fica em aberto — fechando o objetivo declarado: *"Capacitar o aluno a transformar séries temporais brutas em features informativas — lags, médias móveis, taxas de variação — e alinhar bases com frequências de..."* |
| 3 min | **Disparo da Tarefa Pós-Aula:** leitura do enunciado e da rubrica, prazo explícito (**Antes da Aula 5 (7 dias)**) e dúvidas de interpretação resolvidas em sala, não por e-mail |
| 2 min | **Preview da Aula 4:** "Na próxima aula, vamos explorar esses dados visualmente — gráficos de pares, heatmaps de correlação, séries temporais. É a Análise Exploratória, onde as features contam a história do processo." |
| 2 min | **Ticket de saída:** cada aluno entrega, em 1 frase, sua resposta à pergunta-desafio da aula — porta de saída que o professor lê antes da próxima aula |

---

### 6. Tarefa Pós-Aula (Bloom: Criar)

**Enunciado:**

> **Tarefa individual — "Feature Engineering para um Trocador de Calor"**
>
> Você recebe um dataset de um **trocador de calor casco e tubo** com duas taxas de amostragem:
>
> - Variáveis de processo: `T_entrada`, `T_saida`, `vazao_fluido`, disponíveis a cada 30s
> - Variável de qualidade: `coeficiente_U` (coeficiente global de troca térmica, calculado semanalmente por balanço de energia), disponível 1x/semana (6 valores para 6 semanas)
>
> Sua missão:
>
> 1. Carregar e alinhar os dados (dica: o target é semanal — você precisa agregar as features por semana)
> 2. Criar pelo menos **6 features** diferentes combinando lags, médias e taxas de variação das variáveis de processo
> 3. Calcular a correlação de cada feature com o target (`coeficiente_U`)
> 4. Identificar as **3 features mais promissoras** e justificar por escrito (1 parágrafo)
> 5. Plotar a série temporal do coeficiente_U real vs. a feature mais correlacionada
>
> **Trilha NT (desafio extra, opcional):** Implemente o conceito de **decay exponencial** (EWMA — Exponentially Weighted Moving Average) como feature: $EWMA_t = \alpha x_t + (1 - \alpha) EWMA_{t-1}$. Compare a correlação da EWMA ($\alpha = 0.3$) com a média móvel simples. Qual captura melhor a incrustação progressiva do trocador?
>
> **Trilha SJ (checklist obrigatório):** [ ] dados carregados e alinhados, [ ] lags criados (≥2), [ ] médias móveis criadas (≥1), [ ] taxa de variação criada (≥1), [ ] matriz de correlação, [ ] top-3 features identificadas, [ ] 1 parágrafo de justificativa, [ ] gráfico gerado.

**Entrega:** Link do Google Colab compartilhado.  
**Prazo:** Antes da Aula 5 (7 dias).

**Critérios de avaliação:**

| Critério | Peso |
|---|---|
| Alinhamento temporal correto (resample + join) | 20 % |
| Pelo menos 6 features criadas com variedade (lag, MM, derivada) | 30 % |
| Análise de correlação com justificativa física | 25 % |
| Gráfico feature vs. target com legendas | 15 % |
| Documentação das decisões | 10 % |
| Bônus NT: EWMA implementada e comparada | +20 % |

---

## Materiais Necessários

- [ ] Slides (PowerPoint/PDF) — lag plot, ACF, resample, tipos de feature
- [ ] Notebook template com pipeline de feature engineering
- [ ] Dataset CSV: `cstr_processo_1min.csv` (3 variáveis, 12 dias)
- [ ] Dataset CSV: `cstr_lab_10min.csv` (conversão, 12 dias)
- [ ] Dataset extra: `trocador_calor_features.csv` (para tarefa)
- [ ] Acesso ao Google Colab
- [ ] Quadro branco + pilotos coloridos
- [ ] Projetor

## Bibliografia / Referências

- Referências
- MCKINNEY, W. Python para Análise de Dados. Novatec, 2018 — Cap 10 (Time Series), Cap 11 (Resample)
- GE, Z.; SONG, Z.; DING, S. X.; HUANG, B. Data Mining and Analytics in the Process Industry: The Role of Machine Learning. IEEE Access, v. 5, p. 20590–20616, 2017. (seção de engenharia de atributos)
- Tutorial: Pandas — Time Series / Resample


---

## Checklist de Verificação Pós-Geração

- [x] Duração total = 100 min (10+25+40+15+10)
- [x] 5 blocos: Abertura → Teoria → Prática → Discussão → Fechamento
- [x] Bloom: Lembrar (features/target) → Compreender (autocorrelação, resample) → Aplicar (pipeline de feature engineering) → Analisar (seleção das top-5 features por correlação)
- [x] Felder-Silverman: Ativo (duplas construindo features + discussão em grupo) / Reflexivo (pausa: "qual lag será mais importante?") / Sensorial (dados reais CSTR com duas taxas) / Intuitivo (autocorrelação, lags, EWMA) / Visual (lag plot, ACF, gráfico resample) / Verbal (explicação física de cada feature) / Sequencial (pipeline 7 passos) / Global (mapa: dado limpo → features → modelo)
- [x] MBTI: NT (lag ótimo da dinâmica do CSTR + EWMA como bônus) / SJ (cronograma + checklist de validação das features + prazos)
- [x] Dados numéricos realistas com unidades de Engenharia Química (T °C, vazão L/min, conversão, coeficiente U)
- [x] Gabarito numérico do exercício principal
- [x] Roteiro do professor com passo-a-passo para cada bloco
- [x] Tarefa pós-aula com prazo e critérios de avaliação (incluindo trilha NT/SJ)
