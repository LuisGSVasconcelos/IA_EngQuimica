# Plano de Aula: LSTM para Predição Dinâmica — 100 min

**Disciplina:** Inteligência Artificial Aplicada à Engenharia Química  
**Tema:** Aplicação prática de LSTM para previsão do comportamento futuro de variáveis operacionais  
**Objetivo Geral:** Capacitar o aluno a implementar, treinar e avaliar uma rede LSTM (Long Short-Term Memory) em Keras/TensorFlow para predição de séries temporais de processos químicos — compreendendo quando e por que a LSTM supera modelos com lags fixos.

---

## Matriz Pedagógica

| Pilar | Abordagens nesta aula |
|---|---|
| **Bloom** | Lembrar → Compreender → Aplicar → Analisar → Avaliar |
| **Felder-Silverman** | Ativo (implementar LSTM + comparar com MLP+lags) / Reflexivo (pausa: "o que a célula LSTM 'esqueceu' vs 'manteve' na memória?"); Sensorial (dados reais de reator CSTR com dinâmica de 24h) / Intuitivo (estado oculto $h_t$, célula de memória $c_t$, gates); Visual (diagrama da célula LSTM, comparativo LSTM vs MLP, previsão multi-passos) / Verbal (explicação das 3 portas: forget, input, output); Sequencial (dados → sequências → LSTM → avaliar → comparar) / Global (LSTM como a ferramenta para dinâmica de processos com atrasos longos e variáveis) |
| **MBTI** | NT (previsão 1 passo vs N passos à frente — o erro acumula? como mitigar?) + SJ (checklist de dados sequenciais, window size, validação temporal) |

---

## Desenvolvimento (100 min)

### 1. Abertura (10 min) — A Rede que Lembra

| Aspecto | Atividade |
|---|---|
| **Bloom: Lembrar** | "Na aula passada, vimos que processos químicos têm dinâmica ($\tau$, $\theta$). **Qual o problema de usar MLP + lags para um processo com $\theta = 30$ min?**" — eliciar: maldição da dimensionalidade, número fixo de lags |
| **Sensorial** | Exibir **dois gráficos** de predição para um CSTR com $\theta=30$ min: (A) MLP com 30 lags — RMSE 0.08; (B) LSTM — RMSE 0.04, com menos parâmetros. Pergunta: "A LSTM 'aprendeu' a dinâmica com menos parâmetros — como?" |
| **Global** | **Mapa da aula**: MLP+lags (Aula 13) → **LSTM (Aula 14)** → Projeto prático (Módulo 5). A LSTM é a evolução natural para processos com dinâmica complexa. |
| **SJ** | **Cronograma** + **checklist**: [ ] sequências criadas, [ ] LSTM definida, [ ] treinada, [ ] comparada com MLP+lags, [ ] previsão multi-passos testada |
| **NT** | **Desafio**: *"A LSTM com 10 células de memória tem menos parâmetros que uma MLP com 30 lags — mas performance igual ou melhor. Onde está a 'inteligência' que economiza parâmetros?"* |

---

### 2. Teoria (20 min) — LSTM na Prática com Keras

| Aspecto | Atividade |
|---|---|
| **Bloom: Compreender** | Analogia: *"A LSTM é como um operador experiente que acompanha a planta há anos. Ele não precisa olhar 30 manômetros separados — ele desenvolveu uma 'memória interna' que captura o essencial: 'a última vez que a vazão caiu assim, a composição demorou 30 min para responder'. A LSTM faz o mesmo: aprende **o que lembrar, o que esquecer e o que passar adiante**."* |
| **Intuitivo** | Dedução do funcionamento: |
| | **Problema da MLP:** número de lags é fixo e precisa ser definido manualmente. Se $\theta=30$ min, são 30 features. Maldição da dimensionalidade. |
| | **Solução LSTM:** a rede tem **memória interna** ($c_t$) que armazena informação relevante por quantos passos forem necessários. As 3 portas (forget, input, output) decidem: o que esquecer da memória anterior? o que adicionar? o que passar para a saída? |
| | **Dados sequenciais:** ao invés de $(X_t, y_t)$, usamos $(X_{t-window}, \dots, X_t) \rightarrow y_{t+1}$. A LSTM processa a sequência inteira, mantendo estado. |
| **Verbal** | Explicação textual: "No Keras, implementar uma LSTM é surpreendentemente simples: `layers.LSTM(64)`. O Keras cuida de todo o mecanismo das portas. O que você precisa acertar é: (1) o tamanho da janela temporal, (2) o número de células, (3) o formato dos dados — 3D: (amostras, timesteps, features)." |
| **Visual** | **Dois diagramas** nos slides: |
| | (1) **Célula LSTM:** forget gate ($\sigma$), input gate ($\sigma \times \tanh$), cell state ($c_t$), output gate ($\sigma \times \tanh$) |
| | (2) **Dados sequenciais:** como converter uma série temporal 2D em janelas 3D para a LSTM |
| **Sequencial** | **Pipeline LSTM no Keras** no quadro: |
| | 1. Criar sequências: `timeseries_dataset_from_array(X, y, sequence_length=30)` |
| | 2. Definir modelo: `Sequential([LSTM(64), Dense(1)])` |
| | 3. Compilar: `optimizer=Adam(0.001), loss='mse'` |
| | 4. Treinar: `model.fit(X_seq, y_seq, validation_split=0.1)` |
| | 5. Avaliar: comparar com MLP+lags |

**Fórmula chave:**

$$
\text{LSTM: } (f_t, i_t, o_t, \tilde{c}_t) = \sigma / \tanh(W \cdot [h_{t-1}, x_t] + b)
$$
$$
c_t = f_t \odot c_{t-1} + i_t \odot \tilde{c}_t
$$
$$
h_t = o_t \odot \tanh(c_t)
$$

---

### 3. Prática (60 min) — LSTM vs MLP para o CSTR Dinâmico

Dividir em **3 blocos de 20 min**:

#### Bloco A (20 min) — Preparação dos Dados Sequenciais

| Célula | O que fazer | Bloom |
|---|---|---|
| **Célula 1** | Carregar `reator_dinamico.csv` (mesmo dataset da Aula 13). Visualizar série temporal completa. | Aplicar |
| **Célula 2** | Criar **sequências** com `timeseries_dataset_from_array` ou manualmente com `np.lib.stride_tricks.sliding_window_view`. Janela = 30 timesteps, horizonte = 1 passo à frente. | Aplicar |
| **Célula 3** | Dividir em treino/validação/teste **temporalmente** (não aleatório!) — primeiros 70% treino, 15% validação, 15% teste. | Analisar |

#### Bloco B (20 min) — LSTM no Keras

| Célula | O que fazer | Bloom |
|---|---|---|
| **Célula 4** | Definir LSTM: `Sequential([Input(shape=(30, n_features)), LSTM(64), Dropout(0.2), Dense(1)])`. Compilar com Adam (lr=0.001). | **Criar** |
| **Célula 5** | Treinar com EarlyStopping (patience=10). Plotar loss curve. Anotar: quantas épocas treinou? | Aplicar |
| **Célula 6** | Avaliar no teste: RMSE, $R^2$, gráfico predicted vs real. | Avaliar |

#### Bloco C (20 min) — Comparação + Previsão Multi-Passo

| Célula | O que fazer | Bloom |
|---|---|---|
| **Célula 7** | Treinar **MLP com 30 lags** (mesmo pipeline da Aula 13). Calcular RMSE. | Aplicar |
| **Célula 8** | **Comparar:** tabela LSTM vs MLP+lags. Gráfico lado a lado. | Avaliar |
| **Célula 9** | **Previsão multi-passos** (recursiva): usar a predição como próxima entrada e simular 10, 30, 60 min à frente. Plotar. | Analisar |
| **Célula 10** | **Conclusão** (markdown): a LSTM superou a MLP? A previsão multi-passos degrada com que rapidez? O modelo é útil para controle preditivo? | **Criar** |

**Gabarito numérico esperado:**

| Modelo | RMSE (1 passo) | RMSE (10 passos) | Parâmetros |
|---|---|---|---|
| MLP + 30 lags | ~0.06–0.08 | ~0.20–0.30 | ~2.000 |
| **LSTM (64)** | **~0.04–0.06** | **~0.12–0.18** | **~17.000** |

A LSTM deve ter RMSE menor que a MLP em 1 passo e **significativamente menor em multi-passos**, porque a MLP propaga o erro mais rápido (não tem estado interno).

---

### 4. Discussão e Fechamento (10 min)

| Tempo | Atividade |
|---|---|
| 4 min | **Ativo:** Grupos mostram a previsão multi-passos — a LSTM degrada mais graciosamente que a MLP? |
| 3 min | **Bloom: Avaliar:** "A LSTM é **sempre** superior? Não. Se o processo for puramente estático ou o atraso for pequeno e constante, a MLP+lags empata ou ganha (menos parâmetros, mais rápida, mais simples). A LSTM brilha quando: (1) atraso longo e variável, (2) dinâmica complexa, (3) previsão multi-passos necessária." |
| 3 min | **Reflexivo:** "Escreva **1 processo químico** onde você usaria LSTM em vez de MLP+lags — justifique com θ ou τ" |

---

### 5. Tarefa Pós-Aula (Bloom: Criar)

**Enunciado:**

> **Tarefa — "LSTM para Coluna de Destilação"**
>
> Usando `coluna_destilacao_30dias.csv` (composição do destilado como target):
>
> 1. Converta os dados em sequências (window = 60 min = 60 timesteps)
> 2. Treine uma LSTM (camadas: LSTM(64) → LSTM(32) → Dense(1))
> 3. Treine uma MLP com 60 lags (baseline)
> 4. Compare RMSE (1 passo) e RMSE (10 passos)
> 5. Plote predição para 2h de operação (120 min) com ambos os modelos
> 6. Conclusão: LSTM é vantajosa para este processo?
>
> **Trilha NT (desafio extra, opcional):** Teste **2 arquiteturas LSTM** diferentes:
> - LSTM de 1 camada (64 células)
> - LSTM de 2 camadas (64 → 32) com `return_sequences=True`
>
> Qual arquitetura funciona melhor para previsão multi-passos? Adicione **Dropout(0.3)** entre as camadas — o overfitting diminui? O RMSE de teste melhora?
>
> **Trilha SJ (checklist obrigatório):** [ ] dados convertidos em sequências, [ ] janela temporal definida, [ ] LSTM treinada, [ ] MLP+lags treinada, [ ] RMSE 1-passo e 10-passos, [ ] gráfico de predição para 2h, [ ] conclusão.

**Entrega:** Link do Google Colab.  
**Prazo:** Antes da Aula 16 (7 dias).

**Critérios de avaliação:**

| Critério | Peso |
|---|---|
| Criação correta das sequências temporais | 20 % |
| LSTM treinada com validação temporal | 25 % |
| Comparação vs MLP+lags (1 passo + 10 passos) | 25 % |
| Gráfico de predição multi-passos | 15 % |
| Conclusão com recomendação fundamentada | 15 % |
| Bônus NT: 2 arquiteturas + dropout comparados | +20 % |

---

## Materiais Necessários

- [ ] Slides — diagrama LSTM, comparativo MLP vs LSTM, multi-step
- [ ] Notebook template — LSTM + MLP + comparação
- [ ] Dataset: `reator_dinamico.csv` (para prática)
- [ ] Dataset: `coluna_destilacao_30dias.csv` (para tarefa)
- [ ] Google Colab (GPU opcional)
- [ ] Projetor

## Bibliografia / Referências

- Referências
- GÉRON, A. Mãos à Obra. Alta Books, 2021 — Cap 15 (RNN e LSTM)
- Documentação: Keras LSTM
- HOCHREITER & SCHMIDHUBER. Long Short-Term Memory. Neural Computation, 1997 (artigo original)


---

## Checklist de Verificação Pós-Geração

- [x] Duração total = 100 min (10+20+60+10)
- [x] 4 blocos: Abertura → Teoria → Prática (3 sub-blocos) → Discussão
- [x] Bloom: Lembrar (problema da MLP+lags) → Compreender (gates, cell state, sequências 3D) → Aplicar (LSTM Keras) → Analisar (previsão multi-passos) → Avaliar (quando LSTM é vantajosa)
- [x] Felder-Silverman: Ativo (implementar LSTM + comparar) / Reflexivo (pausa: o que a célula 'esqueceu'?) / Sensorial (dados reais de 24h de reator) / Intuitivo (célula de memória, gates) / Visual (diagrama LSTM, multi-passo, comparativo) / Verbal (explicação das 3 portas) / Sequencial (dados → sequências → LSTM → avaliar) / Global (LSTM para dinâmica de processos)
- [x] MBTI: NT (previsão multi-passos, erro acumulado, 2 arquiteturas) / SJ (checklist de sequências + validação temporal)
- [x] Gabarito numérico: LSTM supera MLP em 1 e 10 passos
- [x] Tarefa com dataset de coluna + trilha NT de arquiteturas
