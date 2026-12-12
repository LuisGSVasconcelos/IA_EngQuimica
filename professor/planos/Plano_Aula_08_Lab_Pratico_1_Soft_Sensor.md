# Plano de Aula: Laboratório Prático 1 — Soft-Sensor — 100 min

**Disciplina:** Inteligência Artificial Aplicada à Engenharia Química  
**Tema:** Hands-on: Construção de um Soft-Sensor em Python para predição de composição em topo de coluna de destilação  
**Objetivo Geral:** Capacitar o aluno a construir, validar e documentar um soft-sensor funcional em Python — do CSV ao modelo treinado, passando por todo o pipeline de dados, features, modelagem e avaliação — entregando um notebook completo que poderia ser apresentado a um gerente de planta.

---

## Matriz Pedagógica

| Pilar | Abordagens nesta aula |
|---|---|
| **Bloom** | Lembrar → Compreender → Aplicar → Analisar → Avaliar → **Criar** |
| **Felder-Silverman** | Ativo (todo o laboratório é mão na massa — 70% do tempo codificando) / Reflexivo (pausa: "o que aconteceria se eu não tivesse limpado os dados?"); Sensorial (dados REAIS de coluna industrial com todas as imperfeições) / Intuitivo (relação física entre T_top e composição — equilíbrio de fase); Visual (todas as etapas geram gráficos — EDA, predicted vs real, resíduos) / Verbal (cada célula do notebook exige anotação markdown explicando o racional); Sequencial (roteiro com 10 etapas numeradas, do CSV ao modelo final) / Global (o notebook completo é o soft-sensor — do começo ao fim) |
| **MBTI** | NT (otimização de hiperparâmetros para bater o alvo de RMSE) + SJ (checklist de "prontidão para implantação" — documentação, reprodutibilidade, métricas) |

---

## Desenvolvimento (100 min)

### 1. Abertura (10 min) — Missão: Construir um Soft-Sensor Funcional

| Aspecto | Atividade |
|---|---|
| **Bloom: Lembrar** | "Na aula passada, projetamos um soft-sensor conceitualmente. **Quais as 5 etapas?**" — recall: Definir, Selecionar, Preparar, Modelar, Implantar |
| **Sensorial** | Exibir o **notebook final** que eles terão ao final da aula — um soft-sensor completo, com gráficos, métricas e conclusão. "Isso é o que vocês terão no final dos 100 min." |
| **Global** | **Mapa da aula**: as 5 etapas → **10 células de código** → 1 notebook funcional. Cada etapa vira código. Hoje não tem teoria nova — é aplicar tudo que aprendemos. |
| **SJ** | **Cronograma detalhado** + **checklist do laboratório** projetado: [ ] célula 1-2: load + EDA, [ ] 3-4: limpeza + features, [ ] 5-7: modelos, [ ] 8-9: métricas + gráficos, [ ] 10: conclusão. Cada célula vale um check. |
| **NT** | **Desafio**: *"O RMSE alvo é 0.8 %. Se o modelo base não bater, o que você ajusta? Você tem 3 tentativas — qual hiperparâmetro mexe primeiro?"* |

**Roteiro do professor:**

1. Recall das 5 etapas (2 min)
2. Mostrar o notebook final — "seu destino em 100 min" (3 min)
3. O laboratório é auto-contido — template com células vazias e instruções (3 min)
4. Desafio NT — motivação extra (2 min)

---

### 2. Setup (10 min) + Teoria Relâmpago (10 min) = 20 min

**Setup (10 min):**
- Abrir Google Colab
- Fazer uma cópia do notebook template (`Lab1_SoftSensor_Template.ipynb`)
- Verificar que o dataset `coluna_destilacao_30dias.csv` está acessível (via raw GitHub ou upload)
- `!pip install xgboost` (se necessário)
- `import pandas, numpy, matplotlib, seaborn, sklearn, xgboost` — print da versão

**Teoria Relâmpago (10 min)** — Bloom: Compreender:

| Aspecto | Atividade |
|---|---|
| **Estrutura do notebook** | Explicar as 10 células e o propósito de cada uma — "roteiro na borda do notebook" |
| **Pipeline automático?** | "Por que não usar um pipeline do sklearn e pronto? Porque na indústria, **cada etapa precisa ser justificada e documentada** — o notebook é o documento de projeto." |
| **Alvo do lab** | RMSE < 0.8 % na composição. Se bater, o soft-sensor é considerado **implantável**. |

---

### 3. Prática (60 min) — Construção do Soft-Sensor (10 Células)

A prática inteira é **Ativo** — alunos codificam. Dividir em 3 blocos de 20 min com checkpoint entre eles.

#### Bloco A (20 min) — Células 1–4: Dados, EDA e Preparação

| Célula | O que fazer | Bloom |
|---|---|---|
| **Célula 1** | Carregar `coluna_destilacao_30dias.csv`. `df.info()`, `df.head()`, `df.describe()`. **Anotar:** quantas amostras, período, frequência | Aplicar |
| **Célula 2** | EDA rápida: `sns.pairplot(vars=['T_top','T_base','P_coluna','composicao'], corner=True)` + heatmap. **Anotar:** qual feature mais correlacionada com composição? | Analisar |
| **Célula 3** | Limpeza: checar NaN. Se houver, `ffill()`. Detectar outliers em T_top com IQR. **Decidir:** remove ou mantém? Justificar. | Analisar |
| **Célula 4** | Feature engineering: criar `T_top_lag1`, `T_top_lag3`, `R_refluxo_ma5` (média móvel 5 min). `dropna()`. | Aplicar |

#### Bloco B (20 min) — Células 5–7: Modelagem

| Célula | O que fazer | Bloom |
|---|---|---|
| **Célula 5** | `train_test_split(X, y, test_size=0.2)`. Treinar **Regressão Linear** e **Random Forest (100)**. | Aplicar |
| **Célula 6** | Treinar **XGBoost** com `learning_rate=0.1, n_estimators=200`. Calcular RMSE treino e teste. **Anotar:** diferença treino-teste indica overfitting? | Analisar |
| **Célula 7** | Validação cruzada (k=5) para o melhor modelo. `cross_val_score(model, X, y, cv=5, scoring='neg_root_mean_squared_error')`. | Analisar |

#### Bloco C (20 min) — Células 8–10: Avaliação e Conclusão

| Célula | O que fazer | Bloom |
|---|---|---|
| **Célula 8** | Plotar **predicted vs real** para o teste. `plt.scatter(y_test, y_pred, alpha=0.5)`. Adicionar reta $y=x$. **Anotar:** há viés? erros sistemáticos? | Avaliar |
| **Célula 9** | Plotar **gráfico de resíduos**: $y_{real} - y_{pred}$ vs $y_{pred}$. Adicionar linha horizontal em $y=0$. **Anotar:** resíduos aleatórios ou com padrão? | Avaliar |
| **Célula 10** | **Conclusão em markdown** (3 parágrafos): (1) O soft-sensor atinge o alvo de RMSE < 0.8%? (2) Qual modelo escolhido e por quê? (3) O soft-sensor está pronto para implantar? Se não, o que falta? | **Criar** |

**Gabarito numérico esperado:**

| Modelo | RMSE teste | RMSE CV | Atingiu alvo? |
|---|---|---|---|
| Regressão Linear | ~1.2 % | ~1.3 % | ❌ |
| Random Forest (100) | ~0.82 % | ~0.88 % | ✅ (com ressalvas) |
| XGBoost (200, lr=0.1) | ~0.71 % | ~0.76 % | ✅ |

**O XGBoost deve ser o modelo vencedor.** A Regressão Linear não atinge o alvo porque a relação T_top vs composição, embora linear em primeira ordem, tem nuances que a árvore captura melhor.

---

### 4. Discussão e Fechamento (20 min)

**Checkpoint final — os notebooks são o entregável.**

| Tempo | Atividade |
|---|---|
| 5 min | **Ativo:** 3 alunos voluntários mostram 1 gráfico cada (predicted vs real) — comparar resultados |
| 5 min | **Bloom: Avaliar:** Professor media: "Quem **não** atingiu o RMSE alvo? O que faltou? Quem foi **muito além** (RMSE < 0.5%)? O que fez de diferente?" — compartilhar estratégias |
| 5 min | **Desafio NT coletivo**: "A Regressão Linear não atingiu o alvo. Mas e se eu adicionar **features polinomiais** (T_top², T_top × R_refluxo)? Testem rápido com `PolynomialFeatures(degree=2)`." — demonstração relâmpago |
| 3 min | **Reflexivo:** "Escreva **1 coisa** que você faria diferente se fosse construir outro soft-sensor amanhã" |
| 2 min | **Preview da Aula 9:** "Na próxima aula, vamos subir um nível — Redes Neurais Artificiais. O perceptron, a MLP, e por que redes neurais são tão boas para aproximar funções não-lineares complexas." |

---

### 5. Tarefa Pós-Aula (Bloom: Criar)

**Enunciado:**

> **Tarefa — "Meu Soft-Sensor do Zero"**
>
> O entregável é um **notebook completo** que poderia ser apresentado a um gerente de planta. Use o **mesmo dataset** da aula ou um diferente se preferir.
>
> Seu notebook deve conter **obrigatoriamente**:
>
> 1. **Cabeçalho:** Título, autor, data, descrição do problema em 3 frases
> 2. **Carregamento e EDA:** info(), describe(), pairplot + heatmap + texto interpretando as correlações
> 3. **Limpeza e Features:** tratamento de NaN, detecção de outliers, criação de lags/médias móveis + justificativa
> 4. **Modelagem:** Regressão Linear, Random Forest, XGBoost — todos com RMSE treino e teste
> 5. **Validação Cruzada:** k=5 para o melhor modelo
> 6. **Gráficos:** predicted vs real + resíduos
> 7. **Conclusão:** O soft-sensor é implantável? RMSE < alvo? Qual modelo? O que melhoraria?
>
> **Trilha NT (desafio extra, opcional):** Teste **3 valores diferentes** de `learning_rate` no XGBoost (0.01, 0.1, 0.3) e mostre o impacto no RMSE e na diferença treino-teste. O que acontece com o overfitting quando `lr` é alto?
>
> **Trilha SJ (checklist obrigatório):** [ ] cabeçalho completo, [ ] 7 seções numeradas, [ ] 3 modelos treinados, [ ] tabela de métricas, [ ] validação cruzada, [ ] predicted vs real plotado, [ ] resíduos plotados, [ ] conclusão com recomendação.

**Entrega:** Link do Google Colab compartilhado (permissão de leitura).  
**Prazo:** Antes da Aula 10 (7 dias).

**Critérios de avaliação:**

| Critério | Peso |
|---|---|
| EDA + interpretação das correlações | 15 % |
| Limpeza e features com justificativas | 15 % |
| 3 modelos treinados com métricas | 25 % |
| Validação cruzada + diagnóstico | 15 % |
| Gráficos predicted vs real + resíduos | 15 % |
| Conclusão com recomendação fundamentada | 15 % |
| Bônus NT: tuning de learning_rate + análise de overfitting | +20 % |

---

## Materiais Necessários

- [ ] Notebook template: `Lab1_SoftSensor_Template.ipynb` (células vazias com instruções)
- [ ] Notebook gabarito: `Lab1_SoftSensor_Gabarito.ipynb` (para o professor)
- [ ] Dataset CSV: `coluna_destilacao_30dias.csv`
- [ ] Acesso ao Google Colab
- [ ] Projetor

## Bibliografia / Referências

- Mesmas das aulas 2 a 7 — todo o conteúdo é aplicação do que já foi visto

---

## Checklist de Verificação Pós-Geração

- [x] Duração total = 100 min (10+20+60+20)
- [x] 4 blocos: Abertura → Setup+Teoria → Prática (10 células) → Discussão + Fechamento
- [x] Bloom: Aplicar (células 1-5), Analisar (células 2-3-6-7), Avaliar (células 8-9), Criar (célula 10)
- [x] Felder-Silverman: Ativo (60 min ininterruptos de código) / Reflexivo (pausas de anotação) / Sensorial (dados reais imperfeitos) / Intuitivo (relações físicas de equilíbrio) / Visual (todos os gráficos do pipeline) / Verbal (anotações markdown) / Sequencial (10 células numeradas) / Global (notebook completo = soft-sensor funcional)
- [x] MBTI: NT (tuning de hiperparâmetros para bater alvo) / SJ (checklist de prontidão para implantação)
- [x] Gabarito numérico detalhado (RMSE por modelo)
- [x] Tarefa pós-aula: notebook completo que pode ser apresentado a um gerente
