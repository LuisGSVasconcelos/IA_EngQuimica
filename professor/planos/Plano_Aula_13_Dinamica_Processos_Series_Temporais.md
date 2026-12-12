# Plano de Aula: Dinâmica de Processos e Séries Temporais — 100 min

**Disciplina:** Inteligência Artificial Aplicada à Engenharia Química  
**Tema:** O fator tempo nos processos químicos: atrasos de transporte e resposta dinâmica. Introdução conceitual a redes LSTM  
**Objetivo Geral:** Capacitar o aluno a compreender por que processos químicos são inerentemente dinâmicos (atraso, inércia, acumulação), como modelar séries temporais com features baseadas em tempo, e por que redes recorrentes (LSTM) são necessárias quando a memória do processo importa.

---

## Matriz Pedagógica

| Pilar | Abordagens nesta aula |
|---|---|
| **Bloom** | Lembrar → Compreender → Aplicar → Analisar |
| **Felder-Silverman** | Ativo (simular dinâmica de CSTR no Python + visualizar resposta temporal) / Reflexivo (pausa: "qual a diferença entre um modelo estático e um dinâmico para controle?"); Sensorial (gráficos de resposta ao degrau de processos reais) / Intuitivo (conceito de EDO, atraso de transporte, constante de tempo); Visual (resposta ao degrau, diagrama de blocos dinâmico, comparativo MLP vs LSTM) / Verbal (explicação da intuição física de cada conceito dinâmico); Sequencial (regime estacionário → perturbação → resposta transitória → novo estacionário) / Global (processos químicos SÃO dinâmicos — modelos estáticos são aproximações) |
| **MBTI** | NT (se o atraso de transporte for maior que a constante de tempo, o controle se torna instável — por quê?) + SJ (checklist: características dinâmicas do processo documentadas — τ, θ, Kp) |

---

## Desenvolvimento (100 min)

### 1. Abertura (10 min) — O Tempo Não Para na Planta

| Aspecto | Atividade |
|---|---|
| **Bloom: Lembrar** | "Até agora, todos os nossos modelos tratavam cada linha do dataset como **independente** — a composição agora depende só das variáveis agora. **Isso é fisicamente correto para um CSTR?**" — eliciar: o CSTR tem dinâmica, acumulação, atraso |
| **Sensorial** | Exibir **3 gráficos de resposta ao degrau**: (1) vazão aumenta → temperatura sobe instantaneamente (sensor rápido); (2) vazão aumenta → composição muda **após 10 min** (atraso de transporte); (3) vazão aumenta → temperatura sobe com **inércia** (primeira ordem). Pergunta: "Qual desses modelos um MLP ou XGBoost consegue aprender **sem lags**?" |
| **Global** | **Mapa conceitual**: Modelos Estáticos (MLP, RF, XGB — Aulas 5-10) → **Modelos Dinâmicos (lags, EDO, LSTM — Aulas 13-14)**. A dinâmica é a fronteira entre "chute razoável" e "controle de processo". |
| **SJ** | **Cronograma**: 0-10 min → Abertura; 10-35 min → Teoria (dinâmica de processos); 35-60 min → Prática 1 (simulação); 60-80 min → Prática 2 (LSTM conceitual); 80-100 min → Discussão + tarefa |
| **NT** | **Pergunta desafio**: *"A constante de tempo τ de um CSTR é V/F. Se τ = 10 min e o atraso de transporte θ = 15 min, o que acontece quando você tenta controlar a composição com um PID?"* |

**Roteiro do professor:**

1. Recall: modelos estáticos tratam amostras como independentes (2 min)
2. Os 3 gráficos de resposta ao degrau (4 min)
3. Mapa: estático → dinâmico (2 min)
4. Pergunta desafio — instabilidade por atraso (2 min)

---

### 2. Teoria (25 min) — O que Torna um Processo "Dinâmico"?

| Aspecto | Atividade |
|---|---|
| **Bloom: Compreender** | Analogia: *"Um processo químico é como um navio — você vira o leme (muda a vazão) mas o navio só começa a virar 30 segundos depois (atraso de transporte) e leva 2 minutos para se alinhar no novo rumo (constante de tempo). Ignorar a dinâmica é como navegar olhando só para a posição atual — você nunca chega ao destino."* |
| **Intuitivo** | Dedução dos conceitos dinâmicos: |
| | **Regime estacionário vs. dinâmico:** Estacionário = derivadas zero. Dinâmico = acumulação. A maioria dos dados de planta TEM dinâmica (partidas, perturbações, mudanças de set-point). |
| | **Constante de tempo (τ):** mede a **inércia** do processo. Um CSTR: $\tau = V/F$. τ pequeno = resposta rápida. |
| | **Atraso de transporte (θ):** tempo que o fluido leva para percorrer a tubulação entre o ponto de medição e o ponto de atuação. |
| | **Ganho do processo ($K_p$):** de quanto a saída varia para uma variação unitária na entrada. |
| | **Modelo de primeira ordem + atraso (FOPDT):** $\tau \frac{dy}{dt} + y = K_p u(t - \theta)$ — o modelo mais usado na indústria para identificação de processos. |
| | **Por que MLP falha em dinâmica:** MLP não tem memória. Para capturar dinâmica, você precisa de lags (features $y_{t-1}, u_{t-1}$) — mas quantos lags? Se θ = 15 min e amostragem = 1 min, você precisa de 15 lags — e a MLP começa a sofrer com maldição da dimensionalidade. |
| **Verbal** | Explicação textual: "O **modelo FOPDT** é o cavalo de batalha do engenheiro de processos: com apenas 3 parâmetros ($K_p$, τ, θ) ele descreve a resposta dinâmica de 80% dos processos químicos. Quando o comportamento é mais complexo (segunda ordem, não-linearidade, θ variável), as redes neurais recorrentes (LSTM) entram em cena — porque elas **têm memória interna** para aprender quantos passos de história importam." |
| **Visual** | **Três gráficos** nos slides: |
| | (1) **Resposta ao degrau FOPDT:** identificar graficamente $K_p$, τ, θ |
| | (2) **MLP vs LSTM** para predição de série temporal: MLP janela fixa vs LSTM com memória |
| | (3) **Arquitetura LSTM simplificada:** célula com forget gate, input gate, output gate — fluxo da informação |
| **Sequencial** | **Pipeline para modelagem dinâmica** no quadro: |
| | 1. Identificar se o processo é dinâmico (gráfico série temporal mostra tendência?) |
| | 2. Estimar θ e τ visualmente (resposta ao degrau) |
| | 3. Criar features defasadas (lags até θ+3τ) |
| | 4. Se lags demais → usar LSTM (aprende a memória necessária) |
| | 5. Validar: predição multi-passos à frente |

**Roteiro do professor:**

1. Analogia do navio (2 min)
2. Regime estacionário vs dinâmico (4 min)
3. FOPDT — Kp, τ, θ — interpretação física (6 min)
4. Por que MLP + lags funciona até certo ponto (5 min)
5. LSTM — memória interna — quando e por que usar (5 min)
6. Pipeline para modelagem dinâmica (3 min)

**Slides/Quadro:**

- Slide 1: Resposta ao degrau FOPDT com Kp, τ, θ anotados
- Slide 2: Tabela comparativa: MLP + lags vs LSTM
- Slide 3: Diagrama simplificado da célula LSTM
- Quadro: Pipeline para modelagem dinâmica

**Fórmulas chave:**

$$
\text{FOPDT: } \tau \frac{dy}{dt} + y = K_p u(t - \theta)
$$

$$
\text{CSTR: } \tau = \frac{V}{F} \quad \text{(tempo de residência)}
$$

$$
\text{LSTM: } h_t = f_{\text{LSTM}}(x_t, h_{t-1}, c_{t-1})
$$

---

### 3. Prática (40 min) — Dinâmica na Prática

Dividir em **2 sub-blocos**:

#### 3.1. Exercício Guiado (20 min) — Bloom: Aplicar — Simulação FOPDT + Lags

| Aspecto | Atividade |
|---|---|
| **Bloom: Aplicar** | Simular um processo FOPDT no Python, visualizar resposta ao degrau, identificar Kp, τ, θ. Depois treinar MLP com lags para predizer a saída |
| **Ativo** | Duplas implementam a simulação e o modelo |
| **Reflexivo (2 min)** | Pausa: "Quantos lags você precisou para a MLP funcionar bem? Esse número é ∼ θ + 3τ?" |
| **Sequencial** | Simular → identificar parâmetros → criar lags → treinar MLP → avaliar |
| **Sensorial** | **Dados simulados** de um CSTR com dinâmica FOPDT: τ=10 min, θ=5 min, ruído adicionado. Alimentação varia como degraus aleatórios a cada 30 min. |

**Enunciado:**

> Simule um **CSTR com dinâmica de primeira ordem + atraso** onde a concentração de saída responde a mudanças na vazão de alimentação:
>
> 1. Simule 1000 min de operação com degraus aleatórios na vazão a cada 30 min
> 2. Adicione ruído gaussiano (σ=0.02) na medição de $C_A$
> 3. Plote $F$ e $C_A$ — identifique visualmente θ e τ
> 4. Crie lags de $F$: `shift(1)`, `shift(5)`, `shift(10)`, `shift(15)`, `shift(20)`
> 5. Treine MLPRegressor com esses lags para predizer $C_A$
> 6. Qual o RMSE? Quantos lags foram necessários?

**Resolução esperada:**

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.neural_network import MLPRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_squared_error

# Parâmetros FOPDT
Kp = -0.5        # aumento de vazão DIMINUI concentração
tau = 10.0       # constante de tempo (min)
theta = 5.0      # atraso de transporte (min)
dt = 1.0         # amostragem (min)
t_total = 1000
t = np.arange(0, t_total, dt)
n = len(t)

# Sinal de entrada: degraus aleatórios
np.random.seed(42)
u = np.ones(n) * 10.0  # vazão base (L/min)
for i in range(0, n, 30):
    u[i:] += np.random.uniform(-2, 2)

# Simular FOPDT numericamente (Euler)
y = np.ones(n) * 0.5  # concentração inicial
for i in range(1, n):
    idx = max(0, i - int(theta/dt))
    dy = (-y[i-1] + Kp * u[idx]) / tau
    y[i] = y[i-1] + dy * dt

# Adicionar ruído
y_medido = y + np.random.normal(0, 0.02, n)

# DataFrame
df = pd.DataFrame({'t': t, 'F': u, 'CA': y_medido})

# Criar lags
for lag in [1, 5, 10, 15, 20]:
    df[f'F_lag{lag}'] = df['F'].shift(lag)
df.dropna(inplace=True)

# MLP
features = [f'F_lag{l}' for l in [1, 5, 10, 15, 20]]
X = df[features]
y = df['CA']

split = int(0.8 * len(X))
X_train, X_test = X.iloc[:split], X.iloc[split:]
y_train, y_test = y.iloc[:split], y.iloc[split:]

scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)
X_test_s = scaler.transform(X_test)

mlp = MLPRegressor(hidden_layer_sizes=(32, 16), max_iter=500, random_state=42)
mlp.fit(X_train_s, y_train)

y_pred = mlp.predict(X_test_s)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))
print(f"RMSE (MLP + 5 lags): {rmse:.4f}")

# Plot
plt.figure(figsize=(12, 4))
plt.plot(df.index[split:], y_test, label='CA real')
plt.plot(df.index[split:], y_pred, '--', label='CA predito (MLP + lags)')
plt.legend(); plt.title(f'Predição dinâmica com MLP + lags — RMSE: {rmse:.4f}')
plt.xlabel('Tempo (min)')
plt.show()
```

**Gabarito numérico:**

- τ = 10 min, θ = 5 min → lags até 15-20 são necessários
- MLP com 5 lags ([1, 5, 10, 15, 20]): RMSE ≈ 0.03–0.05
- MLP com 1 lag apenas: RMSE ≈ 0.08–0.12 (não captura atraso)

#### 3.2. Exercício em Grupo (20 min) — Bloom: Analisar — Quantos Lags?

| Aspecto | Atividade |
|---|---|
| **Bloom: Analisar** | Cada grupo testa um **conjunto diferente de lags** e observa o RMSE |
| **Ativo** | Grupos executam o pipeline com diferentes combinações |
| **NT** | **Problema aberto**: "O RMSE melhora sempre que adicionamos mais lags? A partir de quantos lags o ganho é desprezível? E se θ aumentar para 30 min — precisamos de 30 lags? Aí a LSTM começa a fazer sentido." |
| **SJ** | **Checklist**: [ ] processo simulado, [ ] θ e τ identificados, [ ] lags criados, [ ] MLP treinada, [ ] RMSE calculado, [ ] número ótimo de lags encontrado |

**Enunciado:**

| Grupo | Lags usados | θ simulado |
|---|---|---|
| **A** | [1, 2, 3] | 5 min |
| **B** | [1, 5, 10, 15, 20] | 5 min |
| **C** | [1, 5, 10, 15, 20, 30, 40] | 5 min |
| **D** | [1, 5, 10, 15, 20] | 15 min (atraso maior) |

> Qual grupo teve o menor RMSE? A partir de quantos lags o ganho satura? O grupo D (θ=15) conseguiu capturar a dinâmica com lags até 20?

---

### 4. Discussão (15 min)

| Tempo | Atividade |
|---|---|
| 5 min | **Ativo:** Grupos mostram RMSE vs número de lags — curva de saturação |
| 5 min | **Bloom: Avaliar:** Professor media: "Para θ=5 min, 5 lags bastam. Para θ=30 min, você precisa de 30+ lags — e a MLP começa a ter muitas features (maldição da dimensionalidade). É aí que a **LSTM** ganha: ela não precisa de lags explícitos — ela tem memória interna que **aprende** quantos passos de história importam." |
| 5 min | **Reflexivo:** "Escreva **1 regra prática** para decidir entre MLP + lags vs LSTM para um problema de processo" |

### 5. Fechamento e Tarefa (10 min)

| Tempo | Atividade |
|---|---|
| 3 min | **Síntese:** o professor retoma em 3 pontos no quadro — o que a aula provou · o que ela **não** prova · o que fica em aberto — fechando o objetivo declarado: *"Capacitar o aluno a compreender por que processos químicos são inerentemente dinâmicos (atraso, inércia, acumulação), como modelar séries temporais com features..."* |
| 3 min | **Disparo da Tarefa Pós-Aula:** leitura do enunciado e da rubrica, prazo explícito (**Antes da Aula 15 (7 dias)**) e dúvidas de interpretação resolvidas em sala, não por e-mail |
| 2 min | **Preview da Aula 14:** "Na próxima aula, vamos implementar LSTM de verdade — com Keras/TensorFlow — para predizer a composição de um reator CSTR com dinâmica real, usando dados sequenciais." |
| 2 min | **Ticket de saída:** cada aluno entrega, em 1 frase, sua resposta à pergunta-desafio da aula — porta de saída que o professor lê antes da próxima aula |

---

### 6. Tarefa Pós-Aula (Bloom: Criar)

**Enunciado:**

> **Tarefa — "Identificação FOPDT de um Processo Real"**
>
> Usando o dataset `reator_dinamico.csv` (dados reais de um CSTR com degraus na vazão):
>
> 1. Plote a série temporal completa — identifique os degraus
> 2. Isole **um degrau** e estime visualmente Kp, τ, θ (método da tangente ou 63.2%)
> 3. Simule um modelo FOPDT com esses parâmetros e sobreponha ao real
> 4. Calcule o RMSE do modelo FOPDT vs dados reais
> 5. Treine uma MLP com lags para predizer a saída — quantos lags usou? O RMSE da MLP é menor que o FOPDT?
>
> **Trilha NT (desafio extra, opcional):** Se o processo **não for FOPDT** (ex: segunda ordem), como você identifica? Teste `scipy.signal.find_peaks` para detectar oscilações e estime a frequência natural e o fator de amortecimento.
>
> **Trilha SJ (checklist obrigatório):** [ ] série temporal plotada, [ ] degrau isolado, [ ] Kp, τ, θ estimados, [ ] FOPDT simulado vs real, [ ] MLP + lags treinada, [ ] comparação RMSE, [ ] conclusão.

**Entrega:** Link do Google Colab.  
**Prazo:** Antes da Aula 15 (7 dias).

**Critérios de avaliação:**

| Critério | Peso |
|---|---|
| Identificação visual de θ, τ, Kp no degrau | 25 % |
| Simulação FOPDT vs dados reais | 25 % |
| MLP + lags treinada com análise de número de lags | 30 % |
| Comparação FOPDT vs MLP (tabela + gráfico) | 20 % |
| Bônus NT: identificação de segunda ordem | +20 % |

---

## Materiais Necessários

- [ ] Slides (PowerPoint/PDF) — FOPDT, dinâmica, LSTM conceitual
- [ ] Notebook template — simulação FOPDT + MLP + lags
- [ ] Dataset: `reator_dinamico.csv`
- [ ] Google Colab
- [ ] Projetor

## Bibliografia / Referências

- Referências
- SEBORG, D. et al. Process Dynamics and Control. 4ª ed. Wiley, 2016 — Cap 4-6
- GÉRON, A. Mãos à Obra. Alta Books, 2021 — Cap 15 (RNN e LSTM)


---

## Checklist de Verificação Pós-Geração

- [x] Duração total = 100 min (10+25+40+15+10)
- [x] 5 blocos: Abertura → Teoria → Prática (2 sub-blocos) → Discussão → Fechamento
- [x] Bloom: Lembrar (modelos estáticos vs dinâmicos) → Compreender (FOPDT, τ, θ, Kp) → Aplicar (simular FOPDT + MLP lags) → Analisar (quantos lags? saturação?)
- [x] Felder-Silverman: Ativo (simular + treinar) / Reflexivo (pausa: quantos lags?) / Sensorial (dados com ruído realista) / Intuitivo (EDO, atraso, constante de tempo) / Visual (resposta ao degrau, identificação de θ e τ) / Verbal (explicação física de cada conceito) / Sequencial (estacionário → perturbação → dinâmico) / Global (processos SÃO dinâmicos)
- [x] MBTI: NT (instabilidade por atraso, segunda ordem) / SJ (checklist de identificação FOPDT)
- [x] Gabarito numérico: RMSE MLP+lags vs número de lags
- [x] Tarefa com identificação FOPDT de processo real
