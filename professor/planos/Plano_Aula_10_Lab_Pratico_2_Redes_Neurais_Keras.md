# Plano de Aula: Laboratório Prático 2 — Redes Neurais — 100 min

**Disciplina:** Inteligência Artificial Aplicada à Engenharia Química  
**Tema:** Treinamento de uma MLP via Keras (TensorFlow) para estimativa de rendimento em um reator  
**Objetivo Geral:** Capacitar o aluno a construir, treinar, avaliar e ajustar uma rede neural MLP usando Keras/TensorFlow — da definição da arquitetura ao salvamento do modelo treinado — aplicada à predição de rendimento de um reator químico.

---

## Matriz Pedagógica

| Pilar | Abordagens nesta aula |
|---|---|
| **Bloom** | Lembrar → Compreender → Aplicar → Analisar → Avaliar → **Criar** |
| **Felder-Silverman** | Ativo (70% do tempo codificando — construção completa da MLP) / Reflexivo (pausa: "o que a loss curve revela sobre o treinamento?"); Sensorial (dados reais de reator com rendimento medido em laboratório) / Intuitivo (conceito de early stopping, batch size, learning rate); Visual (loss curve, gráfico de arquitetura, predicted vs real) / Verbal (cada célula anotada com decisões de arquitetura e justificativas); Sequencial (pipeline Keras: definir → compilar → treinar → avaliar → salvar) / Global (a MLP como ferramenta para estimar grandezas de difícil medição em tempo real) |
| **MBTI** | NT (tuning de learning rate + batch size para acelerar convergência sem instabilidade) + SJ (checklist de boas práticas Keras + documentação do modelo) |

---

## Desenvolvimento (100 min)

### 1. Abertura (10 min) — Do Scikit-Learn ao Keras

| Aspecto | Atividade |
|---|---|
| **Bloom: Lembrar** | "Na aula passada, usamos MLPRegressor do Scikit-Learn. **O que o Keras oferece a mais?**" — eliciar: mais controle, GPU, camadas customizadas, early stopping, learning rate scheduling |
| **Sensorial** | Exibir **código Keras vs código Scikit-Learn** lado a lado para a mesma MLP. Keras tem mais linhas mas mais controle. Pergunta: "Em que situação a complexidade extra do Keras se justifica?" |
| **Global** | **Mapa da aula:** Dataset reator → Keras Sequential API → Treino com EarlyStopping → Avaliação → **Modelo salvo para implantação**. O entregável não é só métrica — é um modelo treinado que pode ser carregado e usado. |
| **SJ** | **Cronograma** + **checklist da aula**: [ ] setup Keras, [ ] definir arquitetura, [ ] compilar, [ ] treinar com early stopping, [ ] avaliar, [ ] salvar modelo, [ ] comparar com baseline |
| **NT** | **Desafio**: *"O Keras por padrão usa learning_rate=0.001. Se o loss não diminuir nas primeiras 10 épocas, o que você faz: aumenta ou diminui o lr? Qual o sinal na loss curve?"* |

**Roteiro do professor:**

1. Recall: MLPRegressor vs Keras — mais controle, mais responsabilidade (3 min)
2. Código lado a lado — quando a complexidade vale a pena (3 min)
3. O entregável de hoje: um modelo .h5 que pode ser carregado (2 min)
4. Desafio NT — leitura da loss curve (2 min)

---

### 2. Setup + Teoria Relâmpago (20 min)

**Setup (10 min):**
- `!pip install tensorflow` (se necessário)
- Verificar import: `import tensorflow as tf; from tensorflow import keras`
- `print(tf.__version__)` — se < 2.0, reinstalar
- Fazer cópia do template `Lab2_MLP_Keras_Template.ipynb`
- Carregar dataset `reator_rendimento.csv`

**Teoria Relâmpago (10 min)** — Bloom: Compreender:

| Etapa Keras | O que significa | Na prática |
|---|---|---|
| **Sequential API** | Pilha linear de camadas | `model = keras.Sequential([...])` |
| **Dense(neurônios, activation)** | Camada totalmente conectada | `layers.Dense(64, activation='relu')` |
| **Compile(optimizer, loss, metrics)** | Define como o modelo aprende | `adam` + `mse` + `['mae']` |
| **EarlyStopping** | Para de treinar quando loss de validação para de melhorar | `patience=10` (espera 10 épocas sem melhora) |
| **ModelCheckpoint** | Salva o melhor modelo durante o treino | `save_best_only=True` |
| **model.fit()** | Treina | `epochs=200`, `validation_split=0.1` |
| **model.evaluate()** | Avalia no teste | Retorna loss + métricas |
| **model.save()** | Salva para produção | `model.save('soft_sensor_reator.keras')` |

---

### 3. Prática (60 min) — Construindo uma MLP com Keras

Dividir em **3 blocos de 20 min**:

#### Bloco A (20 min) — Células 1–4: Setup, Dados e Baseline

| Célula | O que fazer | Bloom |
|---|---|---|
| **Célula 1** | Importar bibliotecas: `tensorflow, keras, pandas, numpy, sklearn, matplotlib`. Verificar versão. | Aplicar |
| **Célula 2** | Carregar `reator_rendimento.csv`. **Descrição:** reator CSTR com variáveis de processo (T_reator, vazão, pressão, concentração_alimentação) e target = rendimento (%). Análise rápida: `info(), describe(), heatmap()`. | Analisar |
| **Célula 3** | Feature engineering: lags (k=1,2) + média móvel (janela=3) para T_reator. `train_test_split` + `StandardScaler`. | Aplicar |
| **Célula 4** | **Baseline:** treinar XGBoost. RMSE de referência: ~1.5 %. O objetivo da MLP é **bater esse baseline**. | Avaliar |

#### Bloco B (20 min) — Células 5–7: MLP em Keras

| Célula | O que fazer | Bloom |
|---|---|---|
| **Célula 5** | **Definir arquitetura** com Sequential API: `Input(shape=n_features)` → `Dense(64, 'relu')` → `Dropout(0.2)` → `Dense(32, 'relu')` → `Dense(1)`. Explicar cada escolha em texto. | **Criar** |
| **Célula 6** | **Compilar:** `optimizer=Adam(learning_rate=0.001)`, `loss='mse'`, `metrics=['mae']`. **Callbacks:** `EarlyStopping(patience=15, restore_best_weights=True)`, `ReduceLROnPlateau(factor=0.5, patience=5)`. | **Criar** |
| **Célula 7** | **Treinar:** `history = model.fit(X_train, y_train, epochs=200, validation_split=0.1, callbacks=callbacks, batch_size=32, verbose=1)`. Plotar loss curve (treino + validação). | Aplicar |

#### Bloco C (20 min) — Células 8–10: Avaliação e Conclusão

| Célula | O que fazer | Bloom |
|---|---|---|
| **Célula 8** | **Avaliar no teste:** `test_loss, test_mae = model.evaluate(X_test, y_test)`. Predizer: `y_pred = model.predict(X_test)`. Calcular RMSE. | Avaliar |
| **Célula 9** | **Comparar com baseline:** tabela MLP vs XGBoost. Plotar predicted vs real (ambos os modelos lado a lado). | Avaliar |
| **Célula 10** | **Salvar modelo** para implantação: `model.save('soft_sensor_reator.keras')`. Escrever **conclusão** (3 parágrafos): (1) a MLP atingiu/bateu o baseline? (2) quantas épocas até o early stopping? (3) o modelo está pronto para implantar como soft-sensor? | **Criar** |

**Gabarito numérico esperado:**

| Modelo | RMSE teste | $R^2$ teste | Épocas treinadas |
|---|---|---|---|
| XGBoost (baseline) | ~1.50 % | ~0.85 | — |
| **MLP Keras** | **~1.35–1.55 %** | **~0.86–0.88** | **~40–80** (early stopping) |

**Interpretação:** A MLP deve igualar ou superar ligeiramente o XGBoost. O ganho pode ser pequeno para este dataset — o XGBoost é muito competitivo em dados tabulares. O valor do Keras está na **flexibilidade** para arquiteturas mais complexas (LSTM, CNN, modelos híbridos).

---

### 4. Discussão e Fechamento (10 min)

| Tempo | Atividade |
|---|---|
| 4 min | **Ativo:** 2 alunos mostram a loss curve — o early stopping disparou em quantas épocas? O loss de validação oscilou? |
| 3 min | **Bloom: Avaliar:** Professor media: "A MLP bateu o XGBoost? Se não, por quê? **Dados tabulares de processo com < 100k pontos são o território do XGBoost.** A MLP começa a ganhar quando: (1) muitos dados, (2) relação altamente não-linear, (3) você precisa de fine-tuning específico para o processo. Saber **quando não usar** um modelo é tão importante quanto saber usar." |
| 3 min | **Reflexivo:** "Escreva **1 vantagem** do Keras sobre o Scikit-Learn MLPRegressor que você usaria para justificar a complexidade extra" |

---

### 5. Tarefa Pós-Aula (Bloom: Criar)

**Enunciado:**

> **Tarefa — "MLP Keras para Coluna de Destilação"**
>
> Usando o dataset `coluna_destilacao_30dias.csv`, construa uma MLP em Keras seguindo o mesmo pipeline do laboratório:
>
> 1. Features: T_top, T_base, P_coluna, R_refluxo + lags (k=1,3) + média móvel (k=5)
> 2. Target: composição do destilado
> 3. Arquitetura: você decide — tente pelo menos 2 arquiteturas diferentes
> 4. Compile com Adam + EarlyStopping + ReduceLROnPlateau
> 5. Compare com XGBoost (baseline)
> 6. Salve o melhor modelo como `soft_sensor_coluna.keras`
> 7. Conclusão: a MLP superou o XGBoost? Qual arquitetura funcionou melhor? Por quê?
>
> **Trilha NT (desafio extra, opcional):** Teste **3 funções de ativação** diferentes na camada oculta: `relu`, `tanh`, `selu`. Para cada uma: (1) plote a loss curve, (2) anote o RMSE final, (3) explique qual convergiu mais rápido e qual teve o menor RMSE. A ativação importa para dados de processo?
>
> **Trilha SJ (checklist obrigatório):** [ ] 2 arquiteturas testadas, [ ] EarlyStopping usado, [ ] loss curve plotada, [ ] comparado com XGBoost, [ ] modelo salvo (.keras), [ ] conclusão com recomendação.

**Entrega:** Link do Google Colab (com modelo salvo na célula final).  
**Prazo:** Antes da Aula 12 (7 dias).

**Critérios de avaliação:**

| Critério | Peso |
|---|---|
| Pipeline Keras completo (define → compila → treina → avalia → salva) | 25 % |
| Duas arquiteturas testadas e comparadas | 20 % |
| Comparação com XGBoost (tabela + gráfico) | 20 % |
| Loss curve plotada e interpretada | 15 % |
| Conclusão com recomendação fundamentada | 20 % |
| Bônus NT: comparação de 3 ativações com análise | +20 % |

---

## Materiais Necessários

- [ ] Notebook template: `Lab2_MLP_Keras_Template.ipynb`
- [ ] Dataset CSV: `reator_rendimento.csv`
- [ ] Dataset CSV: `coluna_destilacao_30dias.csv` (para tarefa)
- [ ] Acesso ao Google Colab (GPU não necessária — MLP pequena)
- [ ] Projetor

## Bibliografia / Referências

- GÉRON, A. *Mãos à Obra: Aprendizado de Máquina com Scikit-Learn, Keras & TensorFlow*. Alta Books, 2021 — Cap 10 (Keras Sequential API)
- Documentação: [Keras API — Sequential](https://keras.io/guides/sequential_model/)

---

## Checklist de Verificação Pós-Geração

- [x] Duração total = 100 min (10+20+60+10)
- [x] 4 blocos: Abertura → Setup+Teoria → Prática (10 células) → Discussão
- [x] Bloom: Aplicar (células 1-5), Analisar (células 2, 8), Avaliar (células 4, 9), Criar (células 5, 6, 10)
- [x] Felder-Silverman: Ativo (60 min de código) / Reflexivo (pausa: o que a loss curve revela?) / Sensorial (dados reais de reator) / Intuitivo (early stopping, learning rate, batch size) / Visual (loss curve, diagrama arquitetura, predicted vs real) / Verbal (anotações markdown) / Sequencial (pipeline Keras 8 passos) / Global (modelo salvo .keras = pronto para implantar)
- [x] MBTI: NT (tuning de learning rate + batch size + ativações) / SJ (checklist de boas práticas + documentação)
- [x] Gabarito numérico: MLP vs XGBoost comparados
- [x] Tarefa pós-aula com modelo salvo e trilha NT/SJ
