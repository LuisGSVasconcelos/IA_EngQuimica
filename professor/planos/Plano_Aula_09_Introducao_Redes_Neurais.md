# Plano de Aula: Introdução às Redes Neurais Artificiais — 100 min

**Disciplina:** Inteligência Artificial Aplicada à Engenharia Química  
**Tema:** Arquitetura de uma MLP (Perceptron Multicamadas), funções de ativação e intuição do treinamento via backpropagation  
**Objetivo Geral:** Capacitar o aluno a compreender o funcionamento interno de uma rede neural artificial — neurônio, camadas, funções de ativação, feedforward e backpropagation — e implementar uma MLP simples com Scikit-Learn para predição em processo químico.

---

## Matriz Pedagógica

| Pilar | Abordagens nesta aula |
|---|---|
| **Bloom** | Lembrar → Compreender → Aplicar → Analisar |
| **Felder-Silverman** | Ativo (implementar MLP no Colab + brincar com neurônios) / Reflexivo (pausa: "o que o neurônio 'aprendeu' com cada peso?"); Sensorial (dados reais de processo + visualização dos pesos treinados) / Intuitivo (conceito de gradiente descendente, ajuste fino de pesos); Visual (diagrama do neurônio, MLP desenhada, animação de backprop) / Verbal (explicação intuitiva de cada componente); Sequencial (neurônio → camada → MLP → treinamento → predição) / Global (rede neural como aproximador universal de funções — conexão com a não-linearidade dos processos químicos) |
| **MBTI** | NT (o problema do gradiente desaparecendo — por que redes muito profundas são difíceis de treinar?) + SJ (checklist de arquitetura: número de camadas, neurônios, ativação, learning rate) |

---

## Desenvolvimento (100 min)

### 1. Abertura (10 min) — O Neurônio que Aprende

| Aspecto | Atividade |
|---|---|
| **Bloom: Lembrar** | "Até agora usamos Random Forest e XGBoost — modelos baseados em árvores. **O que esses modelos têm em comum?**" — eliciar: dividem o espaço em regiões. "E se a relação entre features e target for uma **curva suave e complexa**?" |
| **Sensorial** | Exibir **scatter plot 3D** interativo (pré-renderizado) de T_top × R_refluxo → composição. A superfície é claramente não-linear e suave. Pergunta: "Uma árvore aproxima isso com degraus. E se quiséssemos uma aproximação **suave e diferenciável**?" |
| **Global** | **Mapa conceitual** das arquiteturas de modelos: Regressão Linear (reta) → Árvores (degraus) → **Redes Neurais (curvas suaves)** → LSTM (dinâmica temporal). Hoje: o neurônio como bloco fundamental. |
| **SJ** | **Cronograma** projetado: 0-10 min → Abertura; 10-35 min → Teoria (neurônio, MLP, backprop); 35-75 min → Prática (MLP no Colab); 75-90 min → Discussão; 90-100 min → Fechamento + tarefa. |
| **NT** | **Pergunta desafio**: *"Um neurônio só consegue aprender relações LINEARES. Como 3 neurônios em camada aprendem uma curva? Onde nasce a não-linearidade?"* |

**Roteiro do professor:**

1. Recall das limitações das árvores — aproximação por degraus (3 min)
2. Superfície não-linear 3D — motivação para redes neurais (3 min)
3. Mapa das arquiteturas (2 min)
4. Pergunta desafio — o segredo da ativação (2 min)

---

### 2. Teoria (25 min) — Do Neurônio à MLP

| Aspecto | Atividade |
|---|---|
| **Bloom: Compreender** | Analogia: *"O neurônio artificial é como uma válvula de controle na planta — recebe sinais de entrada (pressão, temperatura), cada um com um peso (abertura da válvula), soma tudo, e se o total passar de um limiar, 'abre' (ativa) e passa o sinal adiante. Milhares dessas 'válvulas' em paralelo e em série podem aproximar qualquer função."* |
| **Intuitivo** | Dedução de cada componente: |
| | **Neurônio (Perceptron):** $z = \sum_{i=1}^{n} w_i x_i + b$, $a = \sigma(z)$. Peso $w_i$ = importância da feature $x_i$. Viés $b$ = limiar de ativação. |
| | **Função de Ativação ReLU:** $a = \max(0, z)$ — a mais usada hoje. Barata computacionalmente e resolve o problema do gradiente desaparecendo. |
| | **Sigmoid / Tanh:** $a = 1/(1+e^{-z})$ — útil para saídas entre 0 e 1. |
| | **MLP (Multilayer Perceptron):** Camada de entrada → $n$ camadas ocultas com ativação ReLU → camada de saída (regressão: linear, classificação: softmax). |
| | **Feedforward:** o sinal flui da entrada para a saída — $x \rightarrow h_1 \rightarrow h_2 \rightarrow \hat{y}$. |
| | **Backpropagation:** calcula o erro na saída e "propaga para trás" ajustando cada peso $w_{ij}$ na direção que reduz o erro — gradiente descendente. |
| | **Aproximador Universal:** uma MLP com 1 camada oculta + ativação não-linear pode aproximar **qualquer função contínua** com precisão arbitrária (desde que tenha neurônios suficientes). |
| **Verbal** | Explicação textual: "O backpropagation é onde a 'mágica' acontece — mas não é mágica, é cálculo diferencial em cadeia. O erro na saída é uma composição de funções: $Erro = L(\hat{y}(h_2(h_1(x))))$. A regra da cadeia da derivada nos diz como cada peso $w$ contribuiu para o erro, e ajustamos cada um na direção contrária. É gradiente descendente aplicado a uma função composta." |
| **Visual** | **Três diagramas** nos slides: |
| | (1) **Neurônio único:** desenho com setas $x_i \rightarrow w_i \rightarrow \sum \rightarrow \sigma \rightarrow a$ |
| | (2) **MLP com 2 camadas ocultas:** diagrama completo com entrada → oculta1 → oculta2 → saída, pesos anotados |
| | (3) **Gráfico das funções de ativação:** ReLU, Sigmoid, Tanh lado a lado — ver onde cada uma é útil |
| **Sequencial** | **Pipeline de MLP em 5 passos** no quadro: |
| | 1. Definir arquitetura: `MLPRegressor(hidden_layer_sizes=(64, 32), activation='relu')` |
| | 2. Escalar dados: `StandardScaler` — **redes neurais exigem dados normalizados** |
| | 3. Treinar: `model.fit(X_train_scaled, y_train)` |
| | 4. Predizer: `model.predict(X_test_scaled)` |
| | 5. Avaliar: RMSE, $R^2$, predicted vs real |

**Roteiro do professor:**

1. Analogia da válvula de controle (2 min)
2. Neurônio: pesos + viés + ativação (5 min)
3. Funções de ativação — onde cada uma se aplica (4 min)
4. MLP + feedforward — o fluxo da informação (4 min)
5. Backpropagation — a regra da cadeia (5 min)
6. Aproximador universal + normalização dos dados (5 min)

**Slides/Quadro:**

- Slide 1: Diagrama do neurônio artificial com anotações
- Slide 2: MLP com 2 camadas ocultas — completo
- Slide 3: Gráfico das 3 funções de ativação (ReLU, Sigmoid, Tanh)
- Slide 4: Tabela: quando usar cada ativação
- Quadro: Pipeline MLP + regra da cadeia (backprop) conceitual

**Fórmulas chave:**

$$
z = \sum_{i=1}^{n} w_i x_i + b = w \cdot x + b
$$

$$
a_{\text{ReLU}} = \max(0, z) \quad\quad a_{\text{sigmoid}} = \frac{1}{1 + e^{-z}}
$$

$$
\text{Feedforward: } \hat{y} = f_{\text{out}}(W_2 \cdot f_{\text{oculta}}(W_1 \cdot x + b_1) + b_2)
$$

$$
\Delta w_{ij} = -\eta \frac{\partial \text{Erro}}{\partial w_{ij}} \quad (\text{regra da cadeia})
$$

---

### 3. Prática (40 min) — MLP para Predição de Composição

Dividir em **2 sub-blocos**:

#### 3.1. Exercício Guiado (20 min) — Bloom: Aplicar — MLP com Scikit-Learn

| Aspecto | Atividade |
|---|---|
| **Bloom: Aplicar** | Implementar MLPRegressor do sklearn no dataset da coluna de destilação — com escalonamento, treinamento e avaliação |
| **Ativo** | Duplas codificam: escalar → treinar MLP → comparar com XGBoost |
| **Reflexivo (2 min)** | Pausa: "A MLP com (64, 32) tem quantos parâmetros no total? (pesos + biases)" |
| **Sequencial** | Pipeline de 5 passos com células numeradas |
| **Sensorial** | Dataset da coluna de destilação (mesmo das aulas anteriores) — features numéricas em escalas diferentes (T em °C, P em bar, vazão em L/min) |

**Enunciado:**

> Compare uma **MLP** com o **XGBoost** no dataset da coluna de destilação.
>
> 1. Carregue os dados, crie as mesmas features da Aula 8 (lags, médias móveis)
> 2. Escale as features com `StandardScaler` — **importante: fit no treino, transform no teste**
> 3. Treine `MLPRegressor(hidden_layer_sizes=(64, 32), activation='relu', max_iter=500, random_state=42)`
> 4. Calcule RMSE e $R^2$ no teste
> 5. Compare com XGBoost (seus valores de referência)
> 6. A MLP superou o XGBoost? Em velocidade de treinamento? Em precisão?

**Resolução esperada:**

```python
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPRegressor
from sklearn.ensemble import RandomForestRegressor
from xgboost import XGBRegressor
from sklearn.metrics import r2_score, mean_squared_error
import matplotlib.pyplot as plt

# Carregar
df = pd.read_csv('coluna_destilacao_30dias.csv', parse_dates=['timestamp'])
df.set_index('timestamp', inplace=True)

# Features
feature_cols = ['T_top', 'T_base', 'P_coluna', 'R_razao_refluxo', 'F_alimentacao']
df['T_top_lag1'] = df['T_top'].shift(1)
df['T_top_lag3'] = df['T_top'].shift(3)
df['R_ma5'] = df['R_razao_refluxo'].rolling(5).mean()
df.dropna(inplace=True)

X = df[feature_cols + ['T_top_lag1', 'T_top_lag3', 'R_ma5']]
y = df['composicao']

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Escalonamento (CRÍTICO para MLP)
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# MLP
mlp = MLPRegressor(
    hidden_layer_sizes=(64, 32),
    activation='relu',
    solver='adam',
    max_iter=500,
    random_state=42,
    early_stopping=True,
    validation_fraction=0.1
)
mlp.fit(X_train_scaled, y_train)

y_pred_mlp = mlp.predict(X_test_scaled)
rmse_mlp = np.sqrt(mean_squared_error(y_test, y_pred_mlp))
r2_mlp = r2_score(y_test, y_pred_mlp)

# XGBoost (sem escala)
xgb = XGBRegressor(n_estimators=200, learning_rate=0.1, random_state=42)
xgb.fit(X_train, y_train)
y_pred_xgb = xgb.predict(X_test)
rmse_xgb = np.sqrt(mean_squared_error(y_test, y_pred_xgb))
r2_xgb = r2_score(y_test, y_pred_xgb)

# Comparação
print(f"{'Modelo':20s} {'RMSE':>8s} {'R²':>8s}")
print("-" * 40)
print(f"{'MLP (64,32)':20s} {rmse_mlp:.4f}  {r2_mlp:.4f}")
print(f"{'XGBoost (200)':20s} {rmse_xgb:.4f}  {r2_xgb:.4f}")

# Plot comparativo
fig, axes = plt.subplots(1, 2, figsize=(12, 5))
axes[0].scatter(y_test, y_pred_mlp, alpha=0.5)
axes[0].plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], 'r--')
axes[0].set_title(f'MLP — RMSE: {rmse_mlp:.3f}')
axes[0].set_xlabel('Real'); axes[0].set_ylabel('Predito')

axes[1].scatter(y_test, y_pred_xgb, alpha=0.5, color='green')
axes[1].plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], 'r--')
axes[1].set_title(f'XGBoost — RMSE: {rmse_xgb:.3f}')
axes[1].set_xlabel('Real'); axes[1].set_ylabel('Predito')

plt.tight_layout()
```

**Gabarito numérico:**

| Modelo | RMSE teste | $R^2$ teste | Tempo treino |
|---|---|---|---|
| MLP (64, 32) | ~0.75–0.85 % | ~0.88–0.90 | ~5–15s |
| XGBoost (200) | ~0.70–0.80 % | ~0.89–0.91 | ~2–5s |

**Interpretação:** MLP e XGBoost devem ter desempenho similar. A MLP pode ser ligeiramente pior se os hiperparâmetros não estiverem ajustados. O XGBoost é mais fácil de usar (não requer escalonamento, menos sensível a hiperparâmetros). A MLP brilha quando os dados são muito grandes ou a relação é altamente não-linear.

#### 3.2. Exercício em Grupo (20 min) — Bloom: Analisar — Arquitetura da MLP

| Aspecto | Atividade |
|---|---|
| **Bloom: Analisar** | Cada grupo testa uma **arquitetura diferente** de MLP e observa o impacto no RMSE e no overfitting |
| **Ativo** | Grupos modificam `hidden_layer_sizes` e `activation` |
| **NT** | **Problema aberto**: "Por que a MLP com (256, 128, 64) pode ter **RMSE de teste PIOR** que a (64, 32) mesmo com RMSE de treino menor? Qual fenômeno está ocorrendo?" (overfitting + maldição da dimensionalidade dos parâmetros) |
| **SJ** | **Checklist de arquitetura**: [ ] dados escalados, [ ] arquitetura definida, [ ] ativação escolhida, [ ] treino convergiu? (loss curve), [ ] RMSE calculado, [ ] overfitting diagnosticado |

**Enunciado:**

> Cada grupo testa uma combinação diferente de arquitetura e função de ativação:

| Grupo | hidden_layer_sizes | activation |
|---|---|---|
| **A** | (16,) | relu |
| **B** | (64, 32) | relu |
| **C** | (256, 128) | relu |
| **D** | (64, 32) | tanh |

> Para cada arquitetura:
> 1. Treine e meça RMSE treino e teste
> 2. Plote a **curva de perda** (`mlp.loss_curve_`) — o treino convergiu?
> 3. A arquitetura maior (mais parâmetros) sempre melhora o RMSE de teste?
> 4. **Bônus NT:** O `tanh` vs `relu` — qual converge mais rápido? A ativação muda o RMSE final?

---

### 4. Discussão (15 min)

| Tempo | Atividade |
|---|---|
| 5 min | **Ativo:** Grupos reportam: arquitetura → RMSE → convergiu? |
| 5 min | **Bloom: Avaliar:** Professor media: "A MLP é uma ferramenta poderosa, mas **exige mais cuidado** que o XGBoost — escalonamento, tuning, early stopping. Para dados de processo de tamanho médio (< 100k pontos), o XGBoost costuma ganhar. Para **grandes volumes** ou **imagens/texto**, a MLP (e variações) é a única opção. Contexto define a ferramenta." |
| 5 min | **Reflexivo:** "Escreva **1 pré-requisito** que você verificará antes de usar uma MLP (que não precisa verificar para XGBoost)" |

### 5. Fechamento e Tarefa (10 min)

| Tempo | Atividade |
|---|---|
| 3 min | **Síntese:** o professor retoma em 3 pontos no quadro — o que a aula provou · o que ela **não** prova · o que fica em aberto — fechando o objetivo declarado: *"Capacitar o aluno a compreender o funcionamento interno de uma rede neural artificial — neurônio, camadas, funções de ativação, feedforward e backpropagation — e..."* |
| 3 min | **Disparo da Tarefa Pós-Aula:** leitura do enunciado e da rubrica, prazo explícito (**Antes da Aula 11 (7 dias)**) e dúvidas de interpretação resolvidas em sala, não por e-mail |
| 2 min | **Preview da Aula 10:** "Na próxima aula, vamos treinar MLPs com Keras/TensorFlow — mais controle, mais poder, e a porta de entrada para redes profundas. Laboratório Prático 2." |
| 2 min | **Ticket de saída:** cada aluno entrega, em 1 frase, sua resposta à pergunta-desafio da aula — porta de saída que o professor lê antes da próxima aula |

---

### 6. Tarefa Pós-Aula (Bloom: Criar)

**Enunciado:**

> **Tarefa individual — "MLP vs XGBoost para o CSTR"**
>
> Usando o dataset do **reator CSTR** (das aulas anteriores):
>
> 1. Treine uma MLP com arquitetura (64, 32, 16) + ReLU, dados escalados
> 2. Treine um XGBoost (n_estimators=200) como baseline
> 3. Compare RMSE, $R^2$ e **tempo de treinamento** (use `%%time` na célula)
> 4. Plote predicted vs real para ambos (lado a lado)
> 5. A MLP superou o XGBoost? Quando você escolheria uma MLP vs XGBoost?
>
> **Trilha NT (desafio extra, opcional):** Teste MLPs com **1 camada oculta de tamanho variável**: `(2,)`, `(8,)`, `(32,)`, `(128,)`. Plote RMSE teste vs número de neurônios. Existe um **ponto de retorno decrescente**? A partir de quantos neurônios o RMSE de teste para de melhorar?
>
> **Trilha SJ (checklist obrigatório):** [ ] dados escalados, [ ] MLP treinada (qualquer arquitetura), [ ] XGBoost treinado, [ ] tabela comparativa, [ ] gráfico predicted vs real, [ ] conclusão.

**Entrega:** Link do Google Colab compartilhado.  
**Prazo:** Antes da Aula 11 (7 dias).

**Critérios de avaliação:**

| Critério | Peso |
|---|---|
| Pipeline completo (escalonamento → treino → avaliação) | 25 % |
| MLP treinada com hiperparâmetros documentados | 25 % |
| Comparação quantitativa com XGBoost (tabela) | 20 % |
| Gráficos predicted vs real | 15 % |
| Conclusão com recomendação fundamentada | 15 % |
| Bônus NT: curva RMSE vs neurônios — ponto ótimo identificado | +20 % |

---

## Materiais Necessários

- [ ] Slides (PowerPoint/PDF) — neurônio, MLP, funções de ativação, backprop
- [ ] Notebook template com MLPRegressor pipeline
- [ ] Dataset CSV: `coluna_destilacao_30dias.csv`
- [ ] Dataset CSV: `cstr_features.csv` (para tarefa)
- [ ] Acesso ao Google Colab
- [ ] Quadro branco + pilotos coloridos
- [ ] Projetor

## Bibliografia / Referências

- Referências
- GÉRON, A. Mãos à Obra: Aprendizado de Máquina com Scikit-Learn, Keras & TensorFlow. Alta Books, 2021 — Cap 10 (Introdução às Redes Neurais)
- Documentação: Scikit-Learn — MLPRegressor
- Vídeo: 3Blue1Brown — Backpropagation (essencial)


---

## Checklist de Verificação Pós-Geração

- [x] Duração total = 100 min (10+25+40+15+10)
- [x] 5 blocos: Abertura → Teoria → Prática → Discussão → Fechamento
- [x] Bloom: Lembrar (árvores vs MLP?) → Compreender (neurônio, ativação, backprop) → Aplicar (MLPRegressor pipeline) → Analisar (impacto da arquitetura no overfitting)
- [x] Felder-Silverman: Ativo (implementar MLP + experimentar arquiteturas) / Reflexivo (pausa: quantos parâmetros a MLP tem?) / Sensorial (dados reais + visualização da loss curve) / Intuitivo (backprop, regra da cadeia, aproximador universal) / Visual (diagramas neurônio/MLP/ativações) / Verbal (explicação intuitiva de cada conceito) / Sequencial (pipeline 5 passos) / Global (rede neural como aproximador universal de funções)
- [x] MBTI: NT (gradiente desaparecendo, ponto de retorno decrescente em neurônios) / SJ (checklist de arquitetura + prazos)
- [x] Gabarito numérico: MLP e XGBoost comparados
- [x] Roteiro do professor com passo-a-passo para cada bloco
- [x] Tarefa pós-aula com prazo e critérios (incluindo trilha NT/SJ)
