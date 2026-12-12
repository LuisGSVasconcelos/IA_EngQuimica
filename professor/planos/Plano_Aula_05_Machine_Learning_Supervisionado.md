# Plano de Aula: Machine Learning Supervisionado — 100 min

**Disciplina:** Inteligência Artificial Aplicada à Engenharia Química  
**Tema:** Conceitos intuitivos de Regressão Linear, Árvores de Decisão e Random Forest / XGBoost aplicados a processos  
**Objetivo Geral:** Capacitar o aluno a compreender os fundamentos da regressão supervisionada — da regressão linear simples ao ensemble com gradient boosting — treinando e comparando modelos para predição de variáveis de processo (composição, conversão, temperatura).

---

## Matriz Pedagógica

| Pilar | Abordagens nesta aula |
|---|---|
| **Bloom** | Lembrar → Compreender → Aplicar → Analisar → Avaliar |
| **Felder-Silverman** | Ativo (treinar 4 modelos e comparar resultados em duplas) / Reflexivo (pausa: "em que situação a árvore supera a regressão linear?"); Sensorial (dados reais de coluna de destilação — composição real vs predita) / Intuitivo (conceito de função de perda, splitting, ensemble); Visual (árvore de decisão desenhada no quadro, gráfico predicted vs real) / Verbal (explicação intuitiva de cada algoritmo); Sequencial (pipeline: split → treinar → predizer → avaliar → comparar) / Global (mapa: dados → features → modelo → predição → decisão de engenharia) |
| **MBTI** | NT (hiperparâmetros: profundidade da árvore, número de estimadores — o que acontece se eu aumentar?) + SJ (checklist de validação: métricas, overfitting, baseline) |

---

## Desenvolvimento (100 min)

### 1. Abertura (10 min) — Ensinando o Computador a Prever

| Aspecto | Atividade |
|---|---|
| **Bloom: Lembrar** | "Na EDA da Aula 4, vimos que T_top e composição têm correlação $R \approx -0.85$. **Se eu te disser T_top = 78,5 °C, quanto você chuta que é a composição?**" — eliciar a ideia de que uma reta pode aproximar a relação |
| **Sensorial** | Exibir **scatter plot** de T_top vs composição com 3 retas sobrepostas: (1) chute manual, (2) regressão linear, (3) árvore de decisão (mostrando predições em degraus). Pergunta: "Qual parece se ajustar melhor aos dados?" |
| **Global** | **Mapa conceitual** do ML supervisionado: Features ($X$) → Modelo ($f$) → Predição ($\hat{y}$). Comparação com o que eles já sabem: o modelo fenomenológico também é uma função $f$, mas derivada de leis físicas; o modelo de ML aprende $f$ dos dados. |
| **SJ** | **Cronograma** projetado: 0-10 min → Abertura; 10-35 min → Teoria (4 algoritmos); 35-75 min → Prática (treinar e comparar); 75-90 min → Discussão; 90-100 min → Fechamento + tarefa. |
| **NT** | **Pergunta desafio**: *"Se uma árvore de decisão pode desenhar 'degraus' para ajustar qualquer curva, por que não usamos árvores gigantes com profundidade 1000?"* (semente do conceito de overfitting) |

**Roteiro do professor:**

1. Recall da EDA — scatter T_top vs composição (2 min)
2. As 3 retas: qual se ajusta melhor? (3 min)
3. Modelo fenomenológico vs modelo de ML — ambos são funções $y = f(X)$ (3 min)
4. Pergunta desafio — deixar no ar (2 min)

---

### 2. Teoria (25 min) — Quatro Algoritmos, Uma Missão: Predizer

| Aspecto | Atividade |
|---|---|
| **Bloom: Compreender** | Analogia central: *"Cada algoritmo é uma 'ferramenta' diferente para desenhar a curva que liga as features ao target. A regressão linear é uma régua, a árvore é um estêncil, a Random Forest é um comitê de estênceis, e o XGBoost é um comitê que aprende com seus erros."* |
| **Intuitivo** | Dedução de cada modelo: |
| | **Regressão Linear:** $\hat{y} = w_1 x_1 + w_2 x_2 + \dots + w_n x_n + b$ — encontrar os pesos $w_i$ que minimizam o erro quadrático (MSE). Interpretação física: cada $w_i$ diz o quanto $y$ muda quando $x_i$ varia em 1 unidade. |
| | **Árvore de Decisão (Regressão):** Divide o espaço das features em regiões retangulares e atribui o valor médio do target em cada região — como um fluxograma de perguntas binárias. |
| | **Random Forest:** Muitas árvores treinadas em subconjuntos aleatórios dos dados (bootstrap) + subconjuntos aleatórios das features. A predição final é a **média** de todas as árvores. Reduz overfitting. |
| | **XGBoost (Gradient Boosting):** Árvores treinadas **sequencialmente** — cada nova árvore tenta corrigir os erros da combinação anterior. Minimiza uma função de perda gradativamente (gradient descent no espaço de modelos). |
| **Verbal** | Explicação textual: "O XGBoost é hoje o 'canivete suíço' da engenharia química para dados estruturados — ganha 90% dos campeonatos Kaggle e funciona muito bem em dados de processo. Mas é mais sensível a overfitting que a Random Forest." |
| **Visual** | **Três diagramas** nos slides: |
| | (1) Regressão Linear: reta sobre scatter plot com $w_1$ anotado |
| | (2) Árvore de Decisão: fluxograma binário desenhado com $T_{topo} > 78,5 °C$ → sim/não → regiões da composição |
| | (3) Random Forest vs XGBoost: esquema de parallel vs sequential |
| **Sequencial** | **Pipeline de ML em 6 passos** no quadro: |
| | 1. `train_test_split(X, y, test_size=0.2, random_state=42)` — separar treino e teste |
| | 2. Instanciar modelo: `model = LinearRegression()` |
| | 3. Treinar: `model.fit(X_train, y_train)` |
| | 4. Predizer: `y_pred = model.predict(X_test)` |
| | 5. Avaliar: `r2_score(y_test, y_pred)`, `mean_squared_error(y_test, y_pred)` |
| | 6. Comparar: todos os modelos lado a lado |

**Roteiro do professor:**

1. Analogia das ferramentas — régua, estêncil, comitê (3 min)
2. Regressão Linear: interpretação física dos coeficientes (4 min)
3. Árvore de Decisão: fluxograma binário (5 min)
4. Random Forest: bootstrap + aleatoriedade = redução de variância (5 min)
5. XGBoost: correção sequencial de erros (5 min)
6. Pipeline ML de 6 passos — referência para a prática (3 min)

**Slides/Quadro:**

- Slide 1: 4 scatter plots com as predições de cada modelo sobrepostas (mesmo dataset)
- Slide 2: Árvore de decisão desenhada como fluxograma com splits reais
- Slide 3: Random Forest (paralelo) vs Gradient Boosting (sequencial)
- Quadro: Pipeline ML + fórmulas $\hat{y} = Xw + b$, MSE, $R^2$

**Fórmulas chave:**

$$
\text{Regressão Linear: } \hat{y} = w_1 x_1 + w_2 x_2 + \dots + w_n x_n + b
$$

$$
\text{MSE} = \frac{1}{n} \sum_{i=1}^{n} (y_i - \hat{y}_i)^2
$$

$$
R^2 = 1 - \frac{\sum (y_i - \hat{y}_i)^2}{\sum (y_i - \bar{y})^2}
$$

---

### 3. Prática (40 min) — Treinando e Comparando 4 Modelos

Dividir em **2 sub-blocos**:

#### 3.1. Exercício Guiado (20 min) — Bloom: Aplicar — Pipeline de ML

| Aspecto | Atividade |
|---|---|
| **Bloom: Aplicar** | Executar o pipeline completo de ML: split → treinar Regressão Linear → treinar Árvore → treinar Random Forest → treinar XGBoost → avaliar $R^2$ e RMSE |
| **Ativo** | Duplas seguem o roteiro no Colab — cada modelo em uma célula |
| **Reflexivo (2 min)** | Pausa: "Qual modelo você **acha** que vai ter o maior $R^2$ nos dados de treino? E nos de teste?" |
| **Sequencial** | Pipeline de 6 passos com células numeradas — modelo por modelo |
| **Sensorial** | **Dataset**: coluna de destilação (30 dias, 8 variáveis). Target = `composicao_destilado` (teor de etanol no topo). Features = as 7 variáveis restantes |

**Enunciado:**

> Você é o engenheiro de processos e quer **predizer a composição do destilado** em tempo real — um soft-sensor. Usando o dataset de 30 dias da coluna:
>
> 1. Separe X (features: T_top, T_base, P_coluna, F_alimentação, D_destilado, B_resíduo, R_razão_refluxo) e y (target: composicao)
> 2. Divida em treino (80%) e teste (20%) — `random_state=42`
> 3. Treine 4 modelos: `LinearRegression`, `DecisionTreeRegressor(max_depth=5)`, `RandomForestRegressor(n_estimators=100)`, `XGBRegressor(n_estimators=100, learning_rate=0.1)`
> 4. Para cada modelo, calcule $R^2$ e RMSE no treino e no teste
> 5. Crie uma **tabela comparativa** no notebook
> 6. Plote **predicted vs real** para o melhor modelo

**Resolução esperada:**

```python
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_squared_error
import matplotlib.pyplot as plt
# Opcional: pip install xgboost
from xgboost import XGBRegressor

# Carregar
df = pd.read_csv('coluna_destilacao_30dias.csv')
# Remover NaN de shifts (se houver)
df.dropna(inplace=True)

# Features e target
feature_cols = ['T_top', 'T_base', 'P_coluna', 'F_alimentacao',
                'D_destilado', 'B_residuo', 'R_razao_refluxo']
X = df[feature_cols]
y = df['composicao']

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Modelos
modelos = {
    'Regressão Linear': LinearRegression(),
    'Árvore (max_depth=5)': DecisionTreeRegressor(max_depth=5, random_state=42),
    'Random Forest (100)': RandomForestRegressor(n_estimators=100, random_state=42),
    'XGBoost (100)': XGBRegressor(n_estimators=100, learning_rate=0.1, random_state=42)
}

# Treinar e avaliar
resultados = []
for nome, model in modelos.items():
    model.fit(X_train, y_train)
    y_pred_train = model.predict(X_train)
    y_pred_test = model.predict(X_test)
    resultados.append({
        'Modelo': nome,
        'R² treino': r2_score(y_train, y_pred_train),
        'R² teste': r2_score(y_test, y_pred_test),
        'RMSE treino': np.sqrt(mean_squared_error(y_train, y_pred_train)),
        'RMSE teste': np.sqrt(mean_squared_error(y_test, y_pred_test)),
    })

# Tabela
df_result = pd.DataFrame(resultados).round(4)
print(df_result.to_markdown(index=False))

# Plot predicted vs real (melhor modelo)
melhor = modelos['XGBoost (100)']
y_pred = melhor.predict(X_test)
plt.figure(figsize=(6, 6))
plt.scatter(y_test, y_pred, alpha=0.5)
plt.plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], 'r--')
plt.xlabel('Composição real (%, mol)')
plt.ylabel('Composição predita (%, mol)')
plt.title('XGBoost — Predito vs Real (teste)')
plt.tight_layout()
```

**Gabarito numérico:**

| Modelo | $R^2$ treino | $R^2$ teste | RMSE treino | RMSE teste |
|---|---|---|---|---|
| Regressão Linear | ~0.80 | ~0.78 | ~1.2% | ~1.3% |
| Árvore (depth=5) | ~0.90 | ~0.82 | ~0.8% | ~1.2% |
| Random Forest | ~0.96 | ~0.88 | ~0.5% | ~0.9% |
| **XGBoost** | **~0.98** | **~0.90** | **~0.3%** | **~0.8%** |

**Interpretação:** XGBoost deve ter o melhor $R^2$ em teste (~0.90), mas note a diferença treino-teste (0.98 vs 0.90) — há overfitting. A Regressão Linear é mais simples e generaliza melhor relativo ao seu desempenho em treino.

#### 3.2. Exercício em Grupo (20 min) — Bloom: Analisar — Diagnóstico de Overfitting e Seleção

| Aspecto | Atividade |
|---|---|
| **Bloom: Analisar** | Cada grupo recebe um **hiperparâmetro diferente para testar** no Random Forest e observa o impacto no overfitting |
| **Ativo** | Grupos modificam um hiperparâmetro e comparam a tabela de resultados com o grupo ao lado |
| **NT** | **Problema aberto**: "O Random Forest com n_estimators=1000 reduz o overfitting ou aumenta o custo computacional sem ganho? Qual o ponto de retorno decrescente?" |
| **SJ** | **Checklist do experimento**: [ ] split treino/teste, [ ] 4 modelos treinados, [ ] tabela comparativa, [ ] predicted vs real plotado, [ ] melhor modelo identificado, [ ] overfitting diagnosticado (diferença treino-teste) |

**Enunciado:**

> Cada grupo testa uma variação diferente e reporta:

| Grupo | Parâmetro | Valor |
|---|---|---|
| **A** | `max_depth` (Árvore) | 3, 5, 10 |
| **B** | `n_estimators` (Random Forest) | 10, 100, 500 |
| **C** | `max_depth` (Random Forest) | 3, 10, None |
| **D** | `learning_rate` (XGBoost) | 0.01, 0.1, 0.3 |

> Para cada valor, execute o pipeline e anote $R^2$ treino e teste. Respondam:
>
> 1. Qual valor **minimiza a diferença** treino-teste? (menos overfitting)
> 2. Qual valor **maximiza** o $R^2$ de teste?
> 3. Os dois valores são iguais? Se não, qual você escolheria e por quê?
> 4. **Bônus NT:** O grupo D — por que `learning_rate=0.01` é mais lento mas pode generalizar melhor que `learning_rate=0.3`?

---

### 4. Discussão (15 min)

| Tempo | Atividade |
|---|---|
| 5 min | **Ativo:** Cada grupo apresenta 1 descoberta sobre o hiperparâmetro que testou |
| 5 min | **Bloom: Avaliar:** Professor media: "Se você tivesse que **entregar um modelo para o operador da planta usar amanhã**, qual escolheria: Regressão Linear (menos preciso, mas interpretável) ou XGBoost (mais preciso, mas caixa-preta)? **Depende do contexto** — na engenharia química, interpretabilidade salva vidas." |
| 5 min | **Reflexivo:** "Escreva **1 critério** que você usará para escolher entre um modelo simples (regressão linear) e um complexo (XGBoost) num problema real de processo" |

### 5. Fechamento e Tarefa (10 min)

| Tempo | Atividade |
|---|---|
| 3 min | **Síntese:** o professor retoma em 3 pontos no quadro — o que a aula provou · o que ela **não** prova · o que fica em aberto — fechando o objetivo declarado: *"Capacitar o aluno a compreender os fundamentos da regressão supervisionada — da regressão linear simples ao ensemble com gradient boosting — treinando e comparando..."* |
| 3 min | **Disparo da Tarefa Pós-Aula:** leitura do enunciado e da rubrica, prazo explícito (**Antes da Aula 7 (7 dias)**) e dúvidas de interpretação resolvidas em sala, não por e-mail |
| 2 min | **Preview da Aula 6:** "Na próxima aula, vamos medir a qualidade desses modelos como engenheiros — $R^2$, RMSE, MAE, validação cruzada, e o temido overfitting novamente. É a Aula 6 — Avaliação e Validação de Modelos." |
| 2 min | **Ticket de saída:** cada aluno entrega, em 1 frase, sua resposta à pergunta-desafio da aula — porta de saída que o professor lê antes da próxima aula |

---

### 6. Tarefa Pós-Aula (Bloom: Criar)

**Enunciado:**

> **Tarefa individual — "Comparando Modelos para o CSTR"**
>
> Usando o dataset do **reator CSTR** (features + conversão da Aula 3), você deve:
>
> 1. Treinar os mesmos 4 modelos (LinearRegression, DecisionTree, RandomForest, XGBoost)
> 2. Calcular $R^2$ e RMSE para treino e teste
> 3. Criar uma **tabela comparativa** formatada
> 4. Identificar: qual modelo apresentou **maior overfitting**? qual apresentou **melhor generalização**?
> 5. Plotar predicted vs real para o melhor e o pior modelo (lado a lado)
> 6. Escrever **1 parágrafo** recomendando qual modelo você implementaria como soft-sensor — e por quê
>
> **Trilha NT (desafio extra, opcional):** Repita o experimento **sem a feature T_reator** (a variável mais correlacionada). O $R^2$ cai quanto? O modelo ainda é útil? Se a temperatura do reator quebrar, você consegue predizer a conversão só com vazão?
>
> **Trilha SJ (checklist obrigatório):** [ ] 4 modelos treinados, [ ] tabela comparativa, [ ] gráfico predicted vs real (2 subplots), [ ] identificação do modelo com menos overfitting, [ ] parágrafo de recomendação, [ ] respostas às perguntas.

**Entrega:** Link do Google Colab compartilhado.  
**Prazo:** Antes da Aula 7 (7 dias).

**Critérios de avaliação:**

| Critério | Peso |
|---|---|
| Pipeline correto (split → fit → predict → evaluate) | 20 % |
| Tabela comparativa com métricas (treino e teste) | 20 % |
| Identificação correta de overfitting (diferença treino-teste) | 20 % |
| Gráficos predicted vs real com qualidade | 15 % |
| Parágrafo de recomendação com justificativa | 25 % |
| Bônus NT: experimento sem T_reator com análise de impacto | +20 % |

---

## Materiais Necessários

- [ ] Slides (PowerPoint/PDF) — 4 algoritmos, árvore desenhada, pipeline ML
- [ ] Notebook template com pipeline de 6 passos (split → train → evaluate)
- [ ] Dataset CSV: `coluna_destilacao_30dias.csv` (7 features + composição)
- [ ] Dataset CSV: `cstr_features.csv` (da Aula 3, para a tarefa)
- [ ] Acesso ao Google Colab
- [ ] Quadro branco + pilotos coloridos
- [ ] Projetor

## Bibliografia / Referências

- Referências
- GÉRON, A. Mãos à Obra: Aprendizado de Máquina com Scikit-Learn, Keras & TensorFlow. Alta Books, 2021 — Cap 1, 4, 6, 7
- DOBBELAERE, M. R.; PLEHIERS, P. P.; VAN DE VIJVER, R.; STEVENS, C. V.; VAN GEEM, K. M. Machine Learning in Chemical Engineering: Strengths, Weaknesses, Opportunities, and Threats. Engineering, v. 7, n. 9, p. 1201–1211, 2021.
- Documentação: Scikit-Learn — Decision Trees
- Documentação: XGBoost Docs


---

## Checklist de Verificação Pós-Geração

- [x] Duração total = 100 min (10+25+40+15+10)
- [x] 5 blocos: Abertura → Teoria → Prática → Discussão → Fechamento
- [x] Bloom: Lembrar (correlação T_top vs composição) → Compreender (4 algoritmos com analogias) → Aplicar (pipeline split→fit→predict→evaluate) → Analisar (impacto de hiperparâmetros no overfitting) → Avaliar (qual modelo escolher para operação?)
- [x] Felder-Silverman: Ativo (treinar modelos em duplas + experimentar hiperparâmetros) / Reflexivo (pausa: "qual modelo terá melhor $R^2$?") / Sensorial (dados reais de coluna com métricas numéricas) / Intuitivo (função de perda MSE, ensemble, gradient boosting) / Visual (árvore desenhada, predicted vs real plot) / Verbal (explicação intuitiva de cada algoritmo) / Sequencial (pipeline ML de 6 passos) / Global (mapa: dados → features → modelo → predição → decisão)
- [x] MBTI: NT (experimentos com hiperparâmetros — profundidade, estimators, learning rate) / SJ (cronograma + checklist do notebook + prazos + tabela comparativa)
- [x] Dados numéricos realistas com unidades de Engenharia Química (%mol composição, °C, bar)
- [x] Gabarito numérico com tabela de $R^2$ e RMSE esperada
- [x] Roteiro do professor com passo-a-passo para cada bloco
- [x] Tarefa pós-aula com prazo e critérios de avaliação (incluindo trilha NT/SJ)
