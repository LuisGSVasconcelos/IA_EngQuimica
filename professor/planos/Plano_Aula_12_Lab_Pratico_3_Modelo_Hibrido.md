# Plano de Aula: Laboratório Prático 3 — Modelo Híbrido — 100 min

**Disciplina:** Inteligência Artificial Aplicada à Engenharia Química  
**Tema:** Modelagem híbrida de um reator CSTR ou Trocador de Calor — estimativa de coeficiente global $U$ ou cinética $k$ combinando balanço fenomenológico + ML  
**Objetivo Geral:** Capacitar o aluno a implementar um modelo híbrido completo — do balanço fenomenológico ao ML acoplado — validando a consistência física das predições e comparando com modelos puramente baseados em dados.

---

## Matriz Pedagógica

| Pilar | Abordagens nesta aula |
|---|---|
| **Bloom** | Lembrar → Compreender → Aplicar → Analisar → Avaliar → **Criar** |
| **Felder-Silverman** | Ativo (70% do tempo implementando o híbrido no Colab) / Reflexivo (pausa: "o balanço de massa garante consistência física — mas e se o ML estimar k negativo?"); Sensorial (dados reais de CSTR com balanço de massa validado) / Intuitivo (acoplamento de EDO com regressor); Visual (diagrama do modelo híbrido + resultado da extrapolação) / Verbal (anotações markdown com as equações do balanço); Sequencial (pipeline: balanço → calcular parâmetro → ML → acoplar → validar) / Global (modelo híbrido como padrão-ouro para soft-sensors industriais) |
| **MBTI** | NT (e se o balanço estiver errado? o modelo híbrido compensa ou propaga o erro?) + SJ (checklist: equações, parâmetros, ML, acoplamento, validação física) |

---

## Desenvolvimento (100 min)

### 1. Abertura (10 min) — Missão: Implementar um Modelo Híbrido

| Aspecto | Atividade |
|---|---|
| **Bloom: Lembrar** | "Na aula passada, vimos a teoria do modelo híbrido. **Qual a diferença entre o híbrido e o ML puro?**" — eliciar: balanço fenomenológico + ML para parâmetro desconhecido |
| **Sensorial** | Exibir o **notebook final** que eles terão — com gráficos do modelo híbrido vs caixa preta vs caixa branca, incluindo o teste de extrapolação a 130 °C. |
| **Global** | **Mapa do laboratório**: CSTR real → Passo 1: Balanço → Passo 2: $k$ dos dados → Passo 3: ML para $k$ → Passo 4: Acoplar → Passo 5: Validar (interpolação + extrapolação). |
| **SJ** | **Cronograma** + **checklist**: [ ] Passo 1–2 (20 min), [ ] Passo 3 (20 min), [ ] Passo 4–5 (20 min), [ ] Discussão (20 min), [ ] Conclusão (20 min) |
| **NT** | **Desafio**: *"No teste de extrapolação, se o modelo híbrido errar menos que o ML puro, a física 'segurou' a predição. E se o balanço estiver errado — qual o pior caso?"* |

**Roteiro do professor:**

1. Recall (2 min)
2. Mostrar notebook final (3 min)
3. Mapa do laboratório (2 min)
4. Desafio NT — erros de modelagem (3 min)

---

### 2. Setup + Teoria Relâmpago (15 min)

**Setup (5 min):**
- Google Colab, template `Lab3_Hibrido_Template.ipynb`
- Carregar `dados/aula11/cstr_hibrido.csv` (dados com ruído realista)
- `import numpy as np, pandas as pd, matplotlib.pyplot as plt, seaborn as sns`
- `from sklearn.ensemble import RandomForestRegressor`
- `from xgboost import XGBRegressor`

**Teoria Relâmpago (10 min):**

| Passo | O que fazer | Equação/Comando |
|---|---|---|
| 1 | Escrever balanço de massa do CSTR | $V \frac{dC}{dt} = F C_{A0} - F C_A - V k C_A$ |
| 2 | Calcular $k$ dos dados (est. estac.) | $k = \frac{F (C_{A0} - C_A)}{V C_A}$ |
| 3 | Treinar ML para estimar $k$ | `model_k.fit(X_train, k_train)` |
| 4 | Acoplar: $\hat{k} \rightarrow$ balanço $\rightarrow \hat{C}_A$ | $\hat{C}_A = \frac{F C_{A0}}{F + V \hat{k}}$ |
| 5 | Validar: interpolação + extrapolação | RMSE dentro e fora da faixa de treino |

---

### 3. Prática (60 min) — Construindo o Híbrido

Dividir em **3 blocos de 20 min**:

#### Bloco A (20 min) — Passos 1–2: Balanço e Cálculo do Parâmetro

| Célula | O que fazer | Bloom |
|---|---|---|
| **Célula 1** | Carregar `dados/aula11/cstr_hibrido.csv`. `info(), describe(), head()`. Identificar: V=100 L, colunas = T, F, C_A0, C_A | Aplicar |
| **Célula 2** | **Escrever o balanço** em markdown: $C_A = \frac{F C_{A0}}{F + V k}$. Isolar $k$: $k = \frac{F (C_{A0} - C_A)}{V C_A}$. Calcular `k_real` para cada linha. Plotar `k_real vs T` — deve seguir Arrhenius. | **Criar** |
| **Célula 3** | **Análise:** O $k_{real}$ tem ruído de medição ( $C_A$ tem erro de análise). O ML vai suavizar esse ruído. | Analisar |

#### Bloco B (20 min) — Passos 3–4: ML para k e Acoplamento

| Célula | O que fazer | Bloom |
|---|---|---|
| **Célula 4** | Treinar `XGBRegressor` para estimar $k$ a partir de `[T, F, C_A0]`. Split 80/20. Calcular $R^2$ do $k$ predito vs $k$ real. | Aplicar |
| **Célula 5** | **Acoplar:** $\hat{k} \rightarrow \hat{C}_A = \frac{F C_{A0}}{F + V \hat{k}}$. Calcular RMSE de $\hat{C}_A$ vs $C_A$ real. | **Criar** |
| **Célula 6** | **Comparar com caixa preta:** treinar XGBoost direto para $C_A$. Comparar RMSE. | Analisar |

#### Bloco C (20 min) — Passo 5: Validação + Extrapolação

| Célula | O que fazer | Bloom |
|---|---|---|
| **Célula 7** | **Interpolação:** dataset de teste com T=80–110 °C. RMSE híbrido vs caixa preta vs caixa branca ($k$ constante). Tabela. | Avaliar |
| **Célula 8** | **Extrapolação:** dataset com T=125–135 °C (NUNCA vistos no treino). RMSE dos 3 modelos. O híbrido degrada menos? | Avaliar |
| **Célula 9** | Plotar **predicted vs real** (interpolação + extrapolação) para os 3 modelos — 2×3 painéis. | Avaliar |
| **Célula 10** | **Conclusão** (markdown, 3 parágrafos): (1) o híbrido foi superior? (2) a extrapolação confirmou a vantagem? (3) em que contexto você usaria cada modelo? | **Criar** |

**Gabarito numérico esperado:**

| Cenário | Modelo | RMSE | $R^2$ |
|---|---|---|---|
| **Interpolação** | Caixa Branca ($k$ const) | ~0.25 | ~0.55 |
| | Caixa Preta (ML direto) | ~0.10 | ~0.92 |
| | **Híbrido** | **~0.06** | **~0.97** |
| **Extrapolação** | Caixa Branca ($k$ const) | ~0.40 | ~0.30 |
| | Caixa Preta (ML direto) | ~0.50+ | ~0.10 (pode ser negativo) |
| | **Híbrido** | **~0.12** | **~0.85** |

O híbrido deve ser superior em ambos os cenários, com vantagem **dramática na extrapolação**.

---

### 4. Discussão e Fechamento (15 min)

| Tempo | Atividade |
|---|---|
| 5 min | **Ativo:** Grupos mostram o gráfico de extrapolação — o híbrido realmente "segurou"? |
| 5 min | **Bloom: Avaliar:** Professor media: "O modelo híbrido exige que você **conheça o balanço** do processo. Para processos muito complexos ou mal compreendidos, o balanço pode ser incerto — e o híbrido pode ser pior que o ML puro. Saber quando **não usar** o híbrido é a marca do engenheiro maduro." |
| 3 min | **Reflexivo:** "Escreva **1 processo** industrial onde o balanço é bem conhecido (bom para híbrido) e 1 onde o balanço é incerto (melhor usar ML puro)." |
| 2 min | **Preview da Aula 13:** "Na próxima aula, vamos introduzir a dimensão temporal — dinâmica de processos, atrasos de transporte e por que redes LSTM são a ferramenta certa para séries temporais." |

---

### 5. Tarefa Pós-Aula (Bloom: Criar)

**Enunciado:**

> **Tarefa — "Híbrido para Trocador de Calor (completo)"**
>
> Usando o dataset `dados/aula11/trocador_hibrido.csv`, implemente um modelo híbrido completo:
>
> 1. **Balanço de energia:** $Q = U A \Delta T_{ml} = \dot{m} C_p (T_{saída} - T_{entrada})$
> 2. **Calcular $U_{real}$** dos dados
> 3. **Treinar ML** para estimar $U$ a partir de $[\dot{m}, T_{entrada}]$
> 4. **Acoplar:** $\hat{U} \rightarrow \hat{T}_{saída} = T_{entrada} + \frac{\hat{U} A \Delta T_{ml}}{\dot{m} C_p}$
> 5. **Comparar** híbrido vs ML direto vs $U$ constante (interpolação + extrapolação)
> 6. **Conclusão:** qual modelo você implantaria?
>
> **Trilha NT (desafio extra, opcional):** Adicione **ruído gaussiano** com $\sigma=5\%$ nas medições de $T_{saída}$ e refaça a comparação. Qual modelo é mais **robusto** ao ruído? O híbrido (com balanço) filtra o ruído melhor que o ML puro?
>
> **Trilha SJ (checklist obrigatório):** [ ] balanço documentado, [ ] $U_{real}$ calculado, [ ] ML treinado, [ ] acoplamento implementado, [ ] 3 modelos comparados (tabela), [ ] interpolação + extrapolação, [ ] conclusão.

**Entrega:** Link do Google Colab.  
**Prazo:** Antes da Aula 14 (7 dias).

**Critérios de avaliação:**

| Critério | Peso |
|---|---|
| Balanço de energia documentado com equações | 15 % |
| $U_{real}$ calculado e analisado | 15 % |
| ML treinado e acoplado corretamente | 25 % |
| Comparação 3 modelos (tabela + gráficos) | 25 % |
| Conclusão com análise de extrapolação | 20 % |
| Bônus NT: robustez ao ruído | +20 % |

---

## Materiais Necessários

- [ ] Notebook template: `Lab3_Hibrido_Template.ipynb`
- [ ] Dataset: `dados/aula11/cstr_hibrido.csv` (com ruído realista)
- [ ] Dataset: `dados/aula11/trocador_hibrido.csv` (para tarefa)
- [ ] Dataset: extrapolação `dados/aula11/cstr_hibrido_extrapolacao.csv` (T=125–135 °C)
- [ ] Google Colab
- [ ] Projetor

## Bibliografia / Referências

- Mesmas da Aula 11 — todo o conteúdo é aplicação prática

---

## Checklist de Verificação Pós-Geração

- [x] Duração total = 100 min (10+15+60+15)
- [x] 4 blocos: Abertura → Setup+Teoria → Prática (10 células) → Discussão
- [x] Bloom: Aplicar (células 1, 4, 5), Analisar (células 3, 6), Avaliar (células 7, 8, 9), Criar (células 2, 5, 10)
- [x] Felder-Silverman: Ativo (60 min de implementação) / Reflexivo (pausa: e se o ML estimar k negativo?) / Sensorial (dados reais com ruído) / Intuitivo (equações diferenciais + ML) / Visual (diagrama híbrido + extrapolação) / Verbal (anotações com equações) / Sequencial (5 passos) / Global (híbrido como padrão-ouro para soft-sensors)
- [x] MBTI: NT (balanço errado? ruído? robustez) / SJ (checklist de 7 itens)
- [x] Gabarito: híbrido superior, especialmente em extrapolação
- [x] Tarefa com dataset de trocador + trilha NT de robustez ao ruído
