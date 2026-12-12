# Plano de Aula: Modelagem Híbrida e Caixa Cinza — 100 min

**Disciplina:** Inteligência Artificial Aplicada à Engenharia Química  
**Tema:** Acoplamento de balanços fundamentais (massa e energia) com algoritmos baseados em dados para garantir consistência física  
**Objetivo Geral:** Capacitar o aluno a compreender o paradigma da modelagem híbrida (caixa cinza) — onde leis de conservação (balanços) são combinadas com modelos de ML para estimar parâmetros desconhecidos — superando as limitações de modelos puramente fenomenológicos ou puramente baseados em dados.

---

## Matriz Pedagógica

| Pilar | Abordagens nesta aula |
|---|---|
| **Bloom** | Lembrar → Compreender → Aplicar → Analisar → Avaliar |
| **Felder-Silverman** | Ativo (implementar modelo híbrido no Python + comparar resultados) / Reflexivo (pausa: "por que o modelo híbrido generaliza melhor que o ML puro?"); Sensorial (dados reais de reator CSTR com balanço de massa conhecido) / Intuitivo (equações diferenciais ordinárias acopladas a redes neurais); Visual (diagrama de blocos do modelo híbrido — balanço + ML) / Verbal (explicação física de cada termo do balanço e o que o ML estima); Sequencial (1-balanço → 2-parâmetro desconhecido → 3-ML estima → 4-modelo completo) / Global (modelo híbrido como o "melhor dos dois mundos" — física + dados) |
| **MBTI** | NT (se o balanço de massa estiver incompleto, o ML consegue compensar?) + SJ (checklist: equações do balanço documentadas, parâmetros identificados, validação física dos resultados) |

---

## Desenvolvimento (100 min)

### 1. Abertura (10 min) — O Melhor dos Dois Mundos

| Aspecto | Atividade |
|---|---|
| **Bloom: Lembrar** | "Quais as **limitações** de um modelo puramente fenomenológico (balanços de massa e energia)?" — eliciar: parâmetros desconhecidos ($k$, $U$, $C_p$), aproximações, fenômenos não modelados. "E de um modelo puramente baseado em dados (ML)?" — eliciar: extrapolação perigosa, sem consistência física. |
| **Sensorial** | Exibir **3 gráficos de predição** para o mesmo reator CSTR: (A) modelo fenomenológico com $k$ estimado por correlação — erro sistemático; (B) modelo ML (XGBoost) — excelente em interpolação, péssimo em extrapolação; (C) **modelo híbrido** — balanço de massa + ML para estimar $k$ — preciso E fisicamente consistente. |
| **Global** | **Mapa conceitual** dos 3 paradigmas: |
| | **Caixa Branca** (fenomenológico): $ \frac{dC}{dt} = -k(T) C $ — equações conhecidas, parâmetros difíceis |
| | **Caixa Preta** (ML): $ \hat{C} = f(T, F, P) $ — sem física, só padrões |
| | **Caixa Cinza** (híbrido): $ \frac{dC}{dt} = -k_{ML}(T) C $ — balanço fenomenológico + $k$ estimado por ML |
| **SJ** | **Cronograma** projetado + **checklist**: [ ] equações do balanço escritas, [ ] parâmetro desconhecido identificado, [ ] ML treinado para estimar parâmetro, [ ] modelo híbrido integrado, [ ] comparação com ML puro e fenomenológico puro |
| **NT** | **Pergunta desafio**: *"No modelo híbrido, o ML não estima a saída do processo — ele estima um parâmetro físico (k, U). O que acontece com a predição se o ML estimar k com 20% de erro? O balanço de massa 'filtra' o erro ou amplifica?"* |

**Roteiro do professor:**

1. Recall das limitações dos dois paradigmas (4 min)
2. Os 3 gráficos — caixa branca, preta, cinza (3 min)
3. Mapa conceitual dos 3 tipos (2 min)
4. Pergunta desafio (1 min)

---

### 2. Teoria (25 min) — Balanço + ML = Modelo Híbrido

| Aspecto | Atividade |
|---|---|
| **Bloom: Compreender** | Analogia: *"O modelo híbrido é como um engenheiro experiente (balanço fenomenológico) que sabe as leis da física mas não conhece o equipamento específico, auxiliado por um estagiário (ML) que observa os dados e ajusta os parâmetros que o engenheiro não sabe. Juntos, acertam."* |
| **Intuitivo** | Dedução do conceito com o **CSTR**: |
| | **Balanço de massa do CSTR:** $V \frac{dC_A}{dt} = F C_{A0} - F C_A - V k(T) C_A$ |
| | No estado estacionário: $0 = F C_{A0} - F C_A - V k C_A$ |
| | Isolando a constante cinética: $k = \frac{F (C_{A0} - C_A)}{V C_A}$ |
| | **Problema:** $k$ depende da temperatura (Arrhenius: $k = A e^{-E_a/RT}$), mas $A$ e $E_a$ são desconhecidos para este reator |
| | **Solução híbrida:** usar ML para estimar $k$ a partir de $T$ e outras variáveis, **depois** usar $k$ no balanço de massa para predizer $C_A$ |
| | O modelo final **respeita o balanço de massa** — diferentemente de uma rede neural que poderia predizer $C_A$ negativa ou violar conservação |
| **Verbal** | Explicação textual: "A grande vantagem do modelo híbrido é a **extrapolação**. Um ML puro treinado com dados de 80–100 °C não sabe o que acontece a 120 °C — pode predizer qualquer absurdo. O modelo híbrido, ao ter o balanço de massa como 'esqueleto', **sabe** que $C_A$ não pode ficar negativa e que $k$ cresce com $T$ — mesmo que nunca tenha visto $T=120°C$, a predição será fisicamente plausível." |
| **Visual** | **Diagrama de blocos do modelo híbrido** no slide: |
| | $$ \text{Entradas } (T, F, C_{A0}) \rightarrow \boxed{\text{ML (estima } k)} \rightarrow k \rightarrow \boxed{\text{Balanço de Massa}} \rightarrow \hat{C}_A $$ |
| | Comparar com: $$ \text{Entradas } (T, F, C_{A0}) \rightarrow \boxed{\text{ML direto}} \rightarrow \hat{C}_A $$ |
| **Sequencial** | **Pipeline do modelo híbrido em 5 passos** no quadro: |
| | 1. Escrever as equações do balanço de massa/energia do processo |
| | 2. Identificar o **parâmetro desconhecido** ($k$, $U$, $C_p$, eficiência) que o ML estimará |
| | 3. Usar dados históricos para calcular o parâmetro real: $k_{real} = g(C_A, T, F)$ a partir do balanço |
| | 4. Treinar ML (XGBoost, MLP) para predizer $k$ a partir das variáveis operacionais |
| | 5. Acoplar: ML → $k$ → balanço → $\hat{C}_A$ |

**Roteiro do professor:**

1. Analogia do engenheiro experiente + estagiário (3 min)
2. Balanço de massa do CSTR — equação no quadro (5 min)
3. O parâmetro desconhecido $k$ — por que não sabemos seu valor (3 min)
4. ML estima $k$, balanço usa $k$ — o acoplamento (6 min)
5. Por que o híbrido generaliza melhor — extrapolação segura (5 min)
6. Pipeline em 5 passos (3 min)

**Slides/Quadro:**

- Slide 1: Diagrama de blocos do modelo híbrido com setas
- Slide 2: Tabela comparativa: Caixa Branca vs Preta vs Cinza (precisão, extrapolação, interpretabilidade, dados necessários)
- Slide 3: Gráfico extrapolação: ML puro vs híbrido — ver o ML puro disparando para fora do domínio
- Quadro: Balanço de massa do CSTR + equação de $k$ + pipeline 5 passos

**Fórmulas chave:**

$$
\text{Balanço CSTR (est. estac.): } 0 = F C_{A0} - F C_A - V k C_A
$$

$$
k_{\text{real}} = \frac{F (C_{A0} - C_A)}{V C_A} \quad \text{(calculado dos dados)}
$$

$$
\text{ML treina: } \hat{k} = f_{ML}(T, F, C_{A0})
$$

$$
\text{Predição híbrida: } \hat{C}_A = \frac{F C_{A0}}{F + V \hat{k}}
$$

---

### 3. Prática (40 min) — Modelo Híbrido de um CSTR

Dividir em **2 sub-blocos**:

#### 3.1. Exercício Guiado (20 min) — Bloom: Aplicar — Implementação do Híbrido

| Aspecto | Atividade |
|---|---|
| **Bloom: Aplicar** | Implementar o pipeline de 5 passos para o CSTR: calcular $k_{real}$ dos dados → treinar ML para estimar $k$ → acoplar ao balanço → predizer $C_A$ |
| **Ativo** | Duplas implementam cada passo no Colab |
| **Reflexivo (2 min)** | Pausa: "O $k$ calculado dos dados tem ruído — por que o ML ajuda a suavizar?" |
| **Sequencial** | Pipeline 5 passos com células numeradas |
| **Sensorial** | **Dataset sintético realista** de CSTR: 10.000 pontos com $T$ (70–120 °C), $F$ (10–30 L/min), $C_{A0}$ (1–2 mol/L), $C_A$ medido (0.2–1.5 mol/L). A constante $k$ verdadeira segue Arrhenius com $E_a=50$ kJ/mol e $A=10^6$ min⁻¹, mas o aluno **não sabe** esses valores. |

**Enunciado:**

> Você recebeu dados de um **reator CSTR** operando em estado estacionário em diversas condições. Sabe-se que o balanço de massa é:
>
> $$C_A = \frac{F C_{A0}}{F + V k}$$
>
> Mas a constante cinética $k$ é **desconhecida** e varia com a temperatura.
>
> **Passo 1:** Escreva a equação para calcular $k$ a partir dos dados medidos ($F, C_{A0}, C_A$)
> **Passo 2:** Calcule $k_{real}$ para cada linha do dataset e analise sua distribuição
> **Passo 3:** Treine um modelo (XGBoost ou MLP) para estimar $k$ a partir de $T$ e $F$
> **Passo 4:** Use o modelo treinado para predizer $\hat{k}$ e calcule $\hat{C}_A = \frac{F C_{A0}}{F + V \hat{k}}$
> **Passo 5:** Compare o RMSE do modelo híbrido ($\hat{C}_A$) com: (a) um XGBoost que prediz $C_A$ diretamente (caixa preta) e (b) um modelo fenomenológico assumindo $k$ constante (caixa branca simplificada)

**Resolução esperada:**

```python
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_squared_error
from xgboost import XGBRegressor
import matplotlib.pyplot as plt

# Parâmetros conhecidos do reator
V = 100.0  # L

# Carregar dados
df = pd.read_csv('cstr_hibrido.csv')
print(df.head())

# Passo 1: Calcular k_real a partir do balanço
# C_A = (F * C_A0) / (F + V * k)  →  k = (F * (C_A0 - C_A)) / (V * C_A)
df['k_real'] = (df['F_alimentacao'] * (df['C_A0'] - df['C_A'])) / (V * df['C_A'])
print(f"k_real: média={df['k_real'].mean():.4f}, std={df['k_real'].std():.4f}")

# Passo 2: Visualizar k vs T — deve seguir Arrhenius
plt.scatter(df['T_reator'], df['k_real'], alpha=0.3)
plt.xlabel('Temperatura (°C)')
plt.ylabel('k_real (min⁻¹)')
plt.title('Constante cinética real vs Temperatura')
plt.show()

# Passo 3: Treinar ML para estimar k
features = ['T_reator', 'F_alimentacao', 'C_A0']
X = df[features]
y_k = df['k_real']

X_train, X_test, yk_train, yk_test = train_test_split(X, y_k, test_size=0.2, random_state=42)

model_k = XGBRegressor(n_estimators=200, learning_rate=0.1, random_state=42)
model_k.fit(X_train, yk_train)

# Passo 4: Predizer k e calcular C_A híbrido
k_pred = model_k.predict(X_test)
C_A_hibrido = (X_test['F_alimentacao'] * X_test['C_A0']) / (V * k_pred + X_test['F_alimentacao'])

# Passo 5a: Modelo caixa preta (ML direto para C_A)
model_direto = XGBRegressor(n_estimators=200, learning_rate=0.1, random_state=42)
model_direto.fit(X_train, df.loc[X_train.index, 'C_A'])
C_A_direto = model_direto.predict(X_test)

# Passo 5b: Modelo caixa branca (k constante = média)
k_medio = df['k_real'].mean()
C_A_branca = (X_test['F_alimentacao'] * X_test['C_A0']) / (V * k_medio + X_test['F_alimentacao'])

# C_A real
C_A_real = df.loc[X_test.index, 'C_A']

# Comparação
print(f"\n{'Modelo':25s} {'RMSE':>8s} {'R²':>8s}")
print("-" * 45)
def eval_model(nome, y_real, y_pred):
    rmse = np.sqrt(mean_squared_error(y_real, y_pred))
    r2 = r2_score(y_real, y_pred)
    print(f"{nome:25s} {rmse:.4f}  {r2:.4f}")

eval_model('Caixa Branca (k const)', C_A_real, C_A_branca)
eval_model('Caixa Preta (ML direto)', C_A_real, C_A_direto)
eval_model('Híbrido (balanço + ML)', C_A_real, C_A_hibrido)
```

**Gabarito numérico:**

| Modelo | RMSE | $R^2$ | Interpretação |
|---|---|---|---|
| Caixa Branca ($k$ constante) | ~0.25–0.35 | ~0.50–0.60 | Simplificação excessiva |
| Caixa Preta (ML direto) | ~0.08–0.12 | ~0.90–0.95 | Bom em interpolação |
| **Híbrido** | **~0.05–0.08** | **~0.95–0.98** | **Melhor — consistência física + dados** |

**O modelo híbrido deve ser o melhor** porque o balanço de massa "guia" a predição na direção fisicamente correta, enquanto o ML ajusta o parâmetro $k$. O modelo caixa branca é pobre porque $k$ varia com $T$ e não pode ser aproximado por uma constante.

#### 3.2. Exercício em Grupo (20 min) — Bloom: Analisar — Extrapolação

| Aspecto | Atividade |
|---|---|
| **Bloom: Analisar** | Testar os 3 modelos em **dados fora da faixa de treino** (extrapolação) |
| **Ativo** | Grupos recebem um dataset de teste com $T$ acima do máximo de treino (130 °C) |
| **NT** | **Problema aberto**: "O modelo híbrido extrapola bem? E se o balanço de massa estiver **incompleto** (ex:忽略 (ignorar) a variação de $C_p$ com $T$)?" |
| **SJ** | **Checklist do modelo híbrido**: [ ] equações do balanço documentadas, [ ] parâmetro desconhecido identificado, [ ] k calculado dos dados, [ ] ML treinado para k, [ ] predição híbrida vs real, [ ] extrapolação testada, [ ] conclusão |

**Enunciado:**

> O dataset de teste tem **temperaturas de 125–135 °C** — fora da faixa de treino (70–120 °C).
>
> 1. Faça a predição com os 3 modelos (branco, preto, híbrido) nos dados de extrapolação
> 2. Calcule RMSE para cada um — **qual degradou mais?**
> 3. O modelo híbrido ainda é razoável? Por quê?
> 4. **Bônus NT:** O balanço de massa usado no híbrido assume volume constante $V$. Se $V$ variar com a vazão (reator não-ideal), o modelo híbrido degrada? Como melhorar?

---

### 4. Discussão (15 min)

| Tempo | Atividade |
|---|---|
| 5 min | **Ativo:** Grupos reportam o RMSE na extrapolação — diferença entre os 3 modelos |
| 5 min | **Bloom: Avaliar:** Professor media: "O modelo híbrido é sempre superior? **Custo:** você precisa escrever as equações do balanço — o que exige conhecimento de processo. Em processos complexos demais (ex: polimerização) onde o balanço é incerto, o ML puro ainda é a melhor opção." |
| 5 min | **Reflexivo:** "Escreva **1 processo químico** onde você aplicaria modelagem híbrida — qual o balanço? qual o parâmetro estimado por ML?" |

### 5. Fechamento e Tarefa (10 min)

| Tempo | Atividade |
|---|---|
| 3 min | **Síntese:** o professor retoma em 3 pontos no quadro — o que a aula provou · o que ela **não** prova · o que fica em aberto — fechando o objetivo declarado: *"Capacitar o aluno a compreender o paradigma da modelagem híbrida (caixa cinza) — onde leis de conservação (balanços) são combinadas com modelos de ML para estimar..."* |
| 3 min | **Disparo da Tarefa Pós-Aula:** leitura do enunciado e da rubrica, prazo explícito (**Antes da Aula 13 (7 dias)**) e dúvidas de interpretação resolvidas em sala, não por e-mail |
| 2 min | **Preview da Aula 12:** "Na próxima aula, vamos implementar o modelo híbrido na prática — Laboratório Prático 3 — com um reator ou trocador de calor real." |
| 2 min | **Ticket de saída:** cada aluno entrega, em 1 frase, sua resposta à pergunta-desafio da aula — porta de saída que o professor lê antes da próxima aula |

---

### 6. Tarefa Pós-Aula (Bloom: Criar)

**Enunciado:**

> **Tarefa — "Modelo Híbrido para Trocador de Calor"**
>
> Um **trocador de calor casco e tubo** tem seu coeficiente global $U$ descrito por correlações empíricas que podem estar desatualizadas devido à incrustação. O balanço de energia é:
>
> $$Q = U \cdot A \cdot \Delta T_{ml} = \dot{m} \cdot C_p \cdot (T_{saída} - T_{entrada})$$
>
> onde $Q$ é a taxa de transferência, $A$ a área, $\Delta T_{ml}$ a média logarítmica, $\dot{m}$ a vazão mássica e $C_p$ o calor específico.
>
> Usando o dataset `trocador_hibrido.csv` (com medições de $T_{entrada}$, $T_{saída}$, $\dot{m}$, $Q$):
>
> 1. Use o balanço de energia para calcular $U_{real}$ a partir dos dados
> 2. Treine um ML (XGBoost) para estimar $U$ a partir de $\dot{m}$ e $T_{entrada}$
> 3. Use o $U$ estimado para predizer $T_{saída}$ (comparar com real)
> 4. Compare: híbrido vs ML direto vs $U$ constante
> 5. Em qual regime o modelo híbrido é mais vantajoso?
>
> **Trilha NT (desafio extra, opcional):** Teste o modelo híbrido com **dados de incrustação progressiva** ( $U$ cai 30% ao longo do tempo). O ML consegue capturar o drift do $U$? O modelo ainda funciona se você **não incluir o tempo como feature**?
>
> **Trilha SJ (checklist obrigatório):** [ ] equações do balanço escritas, [ ] $U_{real}$ calculado, [ ] ML treinado para $U$, [ ] $T_{saída}$ híbrida calculada, [ ] 3 modelos comparados (tabela), [ ] conclusão.

**Entrega:** Link do Google Colab compartilhado.  
**Prazo:** Antes da Aula 13 (7 dias).

**Critérios de avaliação:**

| Critério | Peso |
|---|---|
| Equações do balanço documentadas | 15 % |
| $U_{real}$ calculado corretamente dos dados | 20 % |
| ML treinado para estimar $U$ | 20 % |
| Comparação 3 modelos (tabela) | 25 % |
| Conclusão com análise de vantagens | 20 % |
| Bônus NT: incrustação + drift temporal | +20 % |

---

## Materiais Necessários

- [ ] Slides (PowerPoint/PDF) — diagrama híbrido, comparação 3 paradigmas, extrapolação
- [ ] Notebook template: 5 passos do modelo híbrido
- [ ] Dataset CSV: `cstr_hibrido.csv` (10.000 pontos)
- [ ] Dataset CSV: `trocador_hibrido.csv` (para tarefa)
- [ ] Acesso ao Google Colab
- [ ] Quadro branco + pilotos coloridos
- [ ] Projetor

## Bibliografia / Referências

- Referências
- GE, Z.; SONG, Z.; DING, S. X.; HUANG, B. Data Mining and Analytics in the Process Industry: The Role of Machine Learning. IEEE Access, v. 5, p. 20590–20616, 2017. (seção de modelos híbridos)
- DOBBELAERE, M. R.; PLEHIERS, P. P.; VAN DE VIJVER, R.; STEVENS, C. V.; VAN GEEM, K. M. Machine Learning in Chemical Engineering: Strengths, Weaknesses, Opportunities, and Threats. Engineering, v. 7, n. 9, p. 1201–1211, 2021.
- VENKATASUBRAMANIAN, V. The promise of artificial intelligence in chemical engineering: is it here, finally? AIChE Journal, v. 65, n. 2, p. 466–478, 2019. (modelos híbridos e integração físico-dados)


---

## Checklist de Verificação Pós-Geração

- [x] Duração total = 100 min (10+25+40+15+10)
- [x] 5 blocos: Abertura → Teoria → Prática → Discussão → Fechamento
- [x] Bloom: Lembrar (limitações caixa branca/preta) → Compreender (balanço + ML = híbrido) → Aplicar (pipeline 5 passos) → Analisar (extrapolação — 3 modelos comparados) → Avaliar (quando o híbrido é/não é vantajoso)
- [x] Felder-Silverman: Ativo (implementar híbrido + comparar 3 modelos) / Reflexivo (pausa: por que o ML ajuda a suavizar o k?) / Sensorial (dados reais de CSTR com balanço conhecido) / Intuitivo (equações diferenciais acopladas a ML) / Visual (diagrama de blocos do híbrido, gráficos extrapolação) / Verbal (explicação física de cada termo do balanço) / Sequencial (pipeline 5 passos) / Global (híbrido = melhor dos dois mundos)
- [x] MBTI: NT (extrapolação, balanço incompleto, drift temporal) / SJ (checklist de equações + parâmetros + validação)
- [x] Gabarito numérico: híbrido supera caixa branca e preta, especialmente em extrapolação
- [x] Tarefa pós-aula com dataset de trocador de calor e trilha NT (incrustação)
