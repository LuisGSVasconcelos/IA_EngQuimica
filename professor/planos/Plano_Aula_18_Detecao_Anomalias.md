# Plano de Aula: Detecção e Diagnóstico de Anomalias — 100 min

**Disciplina:** Inteligência Artificial Aplicada à Engenharia Química  
**Tema:** Métodos não-supervisionados para identificação e diagnóstico de falhas em plantas químicas — PCA (Q-residual e T² de Hotelling), Isolation Forest e Autoencoders  
**Objetivo Geral:** Capacitar o aluno a implementar detectores de anomalia não-supervisionados — aprendendo o que é "normal" sem dados rotulados de falha — computar score de anomalia e calibrar um threshold, avaliar o desempenho via matriz de confusão, e diagnosticar os 4 tipos de falha mais comuns em um reator químico, equilibrando sensibilidade e especificidade.

---

## Matriz Pedagógica

| Pilar | Abordagens nesta aula |
|---|---|
| **Bloom** | Lembrar → Compreender → Aplicar → Analisar → Avaliar → **Criar** |
| **Felder-Silverman** | Ativo (treinar PCA + Isolation Forest + Autoencoder em duplas, rodar e comparar) / Reflexivo (pausa: "falso positivo vs falso negativo — qual custa mais caro na planta? alarme falso perde credibilidade, falha não detectada vira acidente"); Sensorial (dashboard de 2 anos de dados de reator com 4 falhas reais, números e unidades físicas) / Intuitivo (anomalia = ponto de baixa probabilidade na distribuição; trade-off fundamental de classificação, dimensão latente do autoencoder); Visual (biplot PCA 2D com anomalias destacadas, score de anomalia vs tempo com threshold, curva de reconstrução do AE) / Verbal (explicação textual de Q-residual, T², profundidade de isolamento e erro de reconstrução); Sequencial (PCA → Isolation Forest → Autoencoder → threshold → matriz de confusão) / Global (detecção precoce de anomalias = prevenção de acidentes + redução de paradas não-planejadas + confiabilidade do processo) |
| **MBTI** | NT (maturidade técnica: como calibrar o threshold sem dados rotulados — percentil vs. validação cruzada com falhas injetadas por simulação; otimizar o trade-off sensibilidade × especificidade) + SJ (checklist operacional: threshold documentado, matriz de confusão preenchida, taxa de alarmes calculada, plano de ação por tipo de falha) |

---

## Desenvolvimento (100 min)

### 1. Abertura (10 min) — A Agulha no Palheiro de 10.000 Sensores

| Aspecto | Atividade |
|---|---|
| **Bloom: Lembrar** | "Modelos supervisionados precisam de dados rotulados. **E se nunca houve uma falha na planta para rotular?**" — eliciar: métodos não-supervisionados aprendem o que é "normal" e detectam o que é "diferente", sem precisar saber o que é cada falha |
| **Sensorial** | Exibir **painel de 2 anos de dados** de um reator: 99,5% dos pontos normais (azul), 0,5% falhas (vermelho) de 4 tipos distintos. As falhas são visíveis como pontos fora do cluster. Pergunta: "Como detectar automaticamente esses 0,5% sem nunca ter rotulado uma falha?" |
| **Global** | **Mapa conceitual**: Dados não-rotulados → Detector (não-supervisionado) → Score de anomalia → Threshold → Alarme → Operador diagnostica. O detector aprende o padrão "normal" e dispara quando algo foge dele. |
| **SJ** | **Cronograma** projetado: 0-10 min → Abertura; 10-35 min → Teoria (3 métodos); 35-75 min → Prática; 75-90 min → Discussão; 90-100 min → Fechamento + tarefa |
| **NT** | **Pergunta desafio**: *"1% de alarmes falsos em 10.000 sensores = 100 alarmes/dia. O operador vai ignorar todos em uma semana. Mas se o threshold for alto demais para evitar os falsos alarmes, uma falha real passa despercebida. Como calibrar o threshold sem ter dados rotulados?"* |

**Roteiro do professor:**

1. Recall dos modelos supervisionados — "e se não houver rótulos de falha?" (2 min)
2. Dashboard de 2 anos com falhas visíveis — motivação (3 min)
3. Mapa conceitual: detector → score → threshold → alarme (2 min)
4. Cronograma + pergunta desafio (3 min)

---

### 2. Teoria (25 min) — Três Formas de Detectar o Diferente

| Aspecto | Atividade |
|---|---|
| **Bloom: Compreender** | Analogia: *"Anomalia é como uma peça de quebra-cabeças que não se encaixa — você não precisa saber qual é a peça certa, só perceber que algo está fora do padrão. Cada método usa uma 'assinatura' diferente do que é normal: distância ao modelo (PCA), profundidade de isolamento (IF), erro de reconstrução (AE)."* |
| **Intuitivo** | Dedução dos 3 métodos: |
| | **PCA (Principal Component Analysis):** Projeta os dados nas direções de maior variância (componentes principais). Anomalia = ponto com **alta distância ao modelo** — medido pelo **Q-residual** (distância perpendicular ao hiperplano, captura variação não modelada) ou pelo **$T^2$ de Hotelling** (distância no hiperplano, captura valores extremos dos scores). Rápido, linear, interpretável. |
| | **Isolation Forest:** Constrói árvores de partição aleatória. Anomalias são isoladas em **poucos splits** (caem em regiões vazias rápido). Score = profundidade média de isolamento. Robusto, não-linear, eficiente em alta dimensão. |
| | **Autoencoder:** Rede neural que comprime (encoder) e reconstrói (decoder) os dados. Treinada **só com dados normais**. Anomalia = **alto erro de reconstrução** — a rede não aprendeu a reconstruir padrões que nunca viu. Poderoso e não-linear, mas precisa de muitos dados normais. |
| **Verbal** | "Cada método tem um ponto cego: PCA não detecta anomalias que estão **na direção** dos componentes principais (são 'normais' para o PCA mesmo sendo fisicamente anômalas). Isolation Forest falha se a anomalia estiver numa região densa (partida/start-up é raro mas é operação normal). Autoencoder precisa de muitas amostras normais (~10k+) para treinar bem e é mais difícil de interpretar." |
| **Visual** | **Três gráficos:** (1) Biplot PCA 2D: cluster azul de pontos normais, pontos vermelhos distantes; (2) Isolation Forest: partições no espaço mostrando anomalias isoladas rapidamente; (3) Autoencoder: erro de reconstrução vs tempo com linha de threshold |
| **Sequencial** | **Pipeline no quadro:** (1) Treinar cada detector **só com dados normais**; (2) Calcular score de anomalia para cada ponto; (3) Definir threshold (percentil 95, 99 ou 99,5); (4) Classificar: score > threshold = anomalia; (5) Avaliar com dados de teste que contêm falhas conhecidas (matriz de confusão) |

**Conceitos-chave:**

$$
\text{Score de anomalia} \begin{cases} \text{PCA: } Q = \| \mathbf{x} - \hat{\mathbf{x}} \|^2 \text{ ou } T^2 = \mathbf{t}^\top \Lambda^{-1} \mathbf{t} \\ \text{IF: } s(x) = 2^{-\frac{h(x)}{\overline{c}}} \\ \text{AE: } s(x) = \| \mathbf{x} - \text{dec}(\text{enc}(\mathbf{x})) \|^2 \end{cases}
$$

**Trade-off sensibilidade × especificidade:** threshold alto → específico mas pouco sensível (falhas passam); threshold baixo → sensível mas ruidoso (falsos alarmes). Em processos, o custo do falso negativo (acidente/parada) costuma superar o do falso positivo (alarme ignorado).

---

### 3. Prática (40 min)

#### 3.1. Exercício Guiado (20 min) — Bloom: Aplicar — 3 Detectores no Reator

| Aspecto | Atividade |
|---|---|
| **Bloom: Aplicar** | Treinar PCA (Q-residual + T²), Isolation Forest e Autoencoder no dataset de reator com 4 falhas. Calcular scores e comparar matrizes de confusão |
| **Ativo** | Duplas implementam cada detector e comparam desempenho |
| **Reflexivo (2 min)** | Pausa: "O PCA detectou o drift de sensor. O Isolation Forest detectou a válvula presa. O Autoencoder detectou o fouling. Por que métodos diferentes falham em falhas diferentes?" |
| **Sequencial** | Pipeline de 5 passos com células numeradas |
| **Sensorial** | Dataset `reator_4falhas.csv` com 4 falhas: (1) válvula de refrigeração presa (deixa de responder), (2) drift de sensor de temperatura T (deriva +0,1 °C/dia), (3) incrustação/fouling do trocador (U cai 1%/mês), (4) desativação gradual do catalisador (conversão cai 0,5%/semana) |

**Enunciado:**

> Usando o dataset `reator_4falhas.csv` (colunas temporais de T, P, vazão de refrigeração, conversão e U do trocador), treine os três detectores usando apenas os primeiros 60% dos dados (período normal) e avalie nos 40% finais (que contêm as 4 falhas):
>
> 1. **PCA:** padronize, reduza a 3 componentes, calcule Q-residual e T² de Hotelling dos pontos de teste; threshold = percentil 99 do treino
> 2. **Isolation Forest:** `IsolationForest(random_state=42)`; score e classificação pelo threshold
> 3. **Autoencoder:** MLP com encodings [10→5→3→5→10], treinada só no treino normal; anomalia = erro de reconstrução (MSE) acima do percentil 99
> 4. Para cada detector, monte a **matriz de confusão** contra os rótulos reais das 4 falhas
> 5. Preencha a tabela comparativa de acertos por tipo de falha

**Gabarito numérico:** PCA detecta falhas 1 e 2 (válvula e drift); Autoencoder detecta as 4; Isolation Forest detecta apenas a 4. Sensibilidade esperada (F1 global): AE ≈ 0,85, PCA ≈ 0,60, IF ≈ 0,40. PCA-IF detectam em ~5 min após o início da falha; AE detecta fouling/desativação em ~10 min (evolução lenta).

| Método | 1. Válvula presa | 2. Drift sensor | 3. Fouling | 4. Desat. catalisador |
|---|---|---|---|---|
| PCA (Q-residual / T²) | ✅ | ✅ | ❌ | ✅ |
| Isolation Forest | ❌ | ❌ | ❌ | ✅ |
| Autoencoder | ✅ | ✅ | ✅ | ✅ |

#### 3.2. Exercício em Grupo (20 min) — Bloom: Analisar — Threshold e Custo de Decisão

| Aspecto | Atividade |
|---|---|
| **Bloom: Analisar** | Cada grupo escolhe um percentil de threshold (90, 95, 99, 99,5) para um detector e calcula a matriz de confusão, F1, sensibilidade e especificidade |
| **Ativo** | Grupos comparam resultados lado a lado e justificam a escolha |
| **NT** | "Contamination = 1%, 5%, 10% — qual threshold minimiza o **custo total** (alarmes falsos × custo de parada + falhas não detectadas × custo de acidente)? Como calibrar o threshold sem rótulos usando simulação com falhas injetadas?" |
| **SJ** | **Checklist:** [ ] detector PCA, [ ] detector IF, [ ] detector AE, [ ] threshold definido e documentado, [ ] matriz de confusão, [ ] sensibilidade e especificidade calculadas, [ ] melhor método por tipo de falha |

---

### 4. Discussão (15 min)

| Tempo | Atividade |
|---|---|
| 5 min | **Ativo:** Grupos mostram a matriz de confusão e defendem o threshold escolhido |
| 5 min | **Bloom: Avaliar:** "Se calibrarmos o threshold apenas para eliminar falsos alarmes, uma falha de fouling passa despercebida por semanas. Quanto custa isso? Como mitigar com centrais de alarme hierárquicas ou validação por simulação?" (resposta: aceitar mais alarmes com prioridade, cruzar com sinais redundantes, usar engenheiro de avaliação) |
| 5 min | **Reflexivo:** "Escreva **1 cuidado essencial** ao usar um detector não-supervisionado em planta real" |

### 5. Fechamento e Tarefa (10 min)

| Tempo | Atividade |
|---|---|
| 3 min | **Síntese:** o professor retoma em 3 pontos no quadro — o que a aula provou · o que ela **não** prova · o que fica em aberto — fechando o objetivo declarado: *"Capacitar o aluno a implementar detectores de anomalia não-supervisionados — aprendendo o que é "normal" sem dados rotulados de falha — computar score de anomalia e..."* |
| 3 min | **Disparo da Tarefa Pós-Aula:** leitura do enunciado e da rubrica, prazo explícito (**Antes da Aula 20 (7 dias)**) e dúvidas de interpretação resolvidas em sala, não por e-mail |
| 2 min | **Preview da Aula 19:** "Na próxima aula, vamos usar essas detecções para reconfigurar o processo em tempo real — o Controle Preditivo (MPC) em cenários de falha." |
| 2 min | **Ticket de saída:** cada aluno entrega, em 1 frase, sua resposta à pergunta-desafio da aula — porta de saída que o professor lê antes da próxima aula |

---

### 6. Tarefa Pós-Aula (Bloom: Criar)

**Enunciado:**

> Usando o dataset `reator_troca_calor.csv` (2 trocadores + reator, 30 dias), treine PCA, Isolation Forest e Autoencoder aprendendo apenas dados normais. Injete sinteticamente 4 falhas conhecidas (válvula presa, drift de sensor, fouling, desativação de catalisador) e avalie o F1-score de cada detector por tipo de falha.
>
> **Trilha NT:** Calibre o threshold de cada detector minimizando o custo total (defina funções de custo: falso negativo = 10× o falso positivo) e reporte o custo operacional esperado para cada configuração.
>
> **Trilha SJ:** Checklist: [ ] treino só com normais, [ ] 3 detectores, [ ] threshold documentado, [ ] matriz de confusão por falha, [ ] F1 por método, [ ] plano de ação por tipo de falha.

**Entrega:** Link do Google Colab com notebook comentado. Prazo: Antes da Aula 20 (7 dias).

**Critérios de avaliação:**

| Critério | Peso |
|---|---|
| Treino apenas com dados normais | 20 % |
| 3 detectores implementados (PCA, IF, AE) | 20 % |
| F1-score por tipo de falha (matriz) | 25 % |
| Threshold documentado | 15 % |
| Plano de ação por tipo de falha | 20 % |
| Bônus NT: desafio extra implementado | +20 % |

---

## Materiais Necessários
- [ ] Slides — biplot PCA, partições Isolation Forest, erro do Autoencoder, trade-off sensibilidade/especificidade
- [ ] Notebook template — PCA + Isolation Forest + Autoencoder + matriz de confusão
- [ ] Dataset: `reator_4falhas.csv` (aula) e `reator_troca_calor.csv` (tarefa)

## Bibliografia
- Referências
- GÉRON, A. Mãos à Obra. Alta Books, 2021 — Cap. 17 (dimensionality reduction) e Cap. 9 (métodos de detecção)
- LIU, F. T.; TING, K. M.; ZHOU, Z.-H. Isolation Forest. IEEE ICDM, 2008
- CHIANG, L. H.; BRAATZ, R. D.; RUSSELL, E. L. Fault Detection and Diagnosis in Industrial Systems. Springer, 2001
- Documentação: Scikit-learn — anomaly detection


---

## Checklist de Verificação
- [x] Duração total = 100 min
- [x] 5 blocos: Abertura → Teoria → Prática → Discussão → Fechamento
- [x] Prática: 3.1 (Aplicar) + 3.2 (Analisar), com enunciado e gabarito numérico
- [x] Bloom: Lembrar → Compreender → Aplicar → Analisar → Avaliar → Criar
- [x] Felder-Silverman: 4 dimensões representadas (Ativo/Reflexivo, Sensorial/Intuitivo, Visual/Verbal, Sequencial/Global)
- [x] MBTI: NT (otimização do threshold / trade-off) + SJ (checklist operacional)
- [x] Gabarito numérico fornecido
- [x] Roteiro do professor (Abertura)
- [x] Tarefa pós-aula com trilhas NT/SJ
- [x] Matriz Pedagógica, Materiais, Bibliografia e Checklist presentes
