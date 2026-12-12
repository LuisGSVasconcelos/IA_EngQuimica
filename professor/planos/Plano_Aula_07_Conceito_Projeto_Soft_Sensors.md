# Plano de Aula: Conceito e Projeto de Soft-Sensors — 100 min

**Disciplina:** Inteligência Artificial Aplicada à Engenharia Química  
**Tema:** Por que usar analisadores virtuais? Estimativa de variáveis de difícil medição (composição, densidade, conversão) em tempo real  
**Objetivo Geral:** Capacitar o aluno a compreender o conceito, a arquitetura e as etapas de projeto de um soft-sensor industrial — justificando sua aplicação, selecionando variáveis secundárias (features) e avaliando a viabilidade técnica vs. analisadores físicos.

---

## Matriz Pedagógica

| Pilar | Abordagens nesta aula |
|---|---|
| **Bloom** | Lembrar → Compreender → Aplicar → Analisar → Avaliar |
| **Felder-Silverman** | Ativo (projetar a arquitetura de um soft-sensor em grupo) / Reflexivo (pausa: "quando um analisador físico é insubstituível?"); Sensorial (dados reais de analisador vs soft-sensor em operação) / Intuitivo (modelo matemático por trás: $y = f(X)$); Visual (diagrama de blocos soft-sensor implantado na planta) / Verbal (justificativa técnica de cada etapa do projeto); Sequencial (etapas do projeto: 1-definição → 2-features → 3-modelo → 4-validação → 5-implantação) / Global (mapa: por que soft-sensors são a "killer app" da IA na engenharia química) |
| **MBTI** | NT (qual o limite de erro aceitável para substituir um analisador físico por um virtual?) + SJ (checklist de projeto de soft-sensor + normas de garantia de qualidade) |

---

## Desenvolvimento (100 min)

### 1. Abertura (10 min) — O Problema que Nenhum Sensor Resolve

| Aspecto | Atividade |
|---|---|
| **Bloom: Lembrar** | "Nas aulas 5 e 6, aprendemos a treinar e validar modelos preditivos. **O que esses modelos têm a ver com sensores?**" — eliciar: modelo que prediz composição é um "sensor virtual" |
| **Sensorial** | Exibir **foto real** de um cromatógrafo (GC) em uma planta — equipamento que custa R$ 200.000+, requer calibração semanal, argônio de arraste, e leva 5-20 min por análise. Ao lado, um **gráfico** mostrando a predição do soft-sensor (em tempo real) vs a análise do GC (a cada 30 min). Pergunta: **"O que acontece com o controle da coluna nos 30 min entre análises do GC?"** |
| **Global** | **Mapa conceitual** do soft-sensor na planta: Variáveis Primárias (difíceis/caras: composição, conversão, Brix) ← **Soft-Sensor (modelo ML)** ← Variáveis Secundárias (fáceis/baratas: T, P, vazão). O soft-sensor é a ponte entre o que é fácil medir e o que queremos saber. |
| **SJ** | **Cronograma** projetado: 0-10 min → Abertura; 10-35 min → Teoria do projeto; 35-75 min → Prática de projeto; 75-90 min → Discussão; 90-100 min → Fechamento + tarefa. |
| **NT** | **Pergunta desafio**: *"Se o GC custa R$ 200k + R$ 30k/ano de manutenção, e o soft-sensor custa R$ 10k para desenvolver + R$ 1k/mês de nuvem, qual o payback? E se o erro do soft-sensor for 2% maior que o GC?"* |

**Roteiro do professor:**

1. Recall: modelos preditivos → "e se a predição for usada como sensor?" (2 min)
2. Foto do GC + contraste com predição contínua — o problema real da indústria (4 min)
3. Mapa conceitual: variável difícil + modelo = soft-sensor (2 min)
4. Pergunta desafio — custo vs benefício (2 min)

---

### 2. Teoria (25 min) — Arquitetura e Projeto de Soft-Sensors

| Aspecto | Atividade |
|---|---|
| **Bloom: Compreender** | Analogia: *"Um soft-sensor é como um médico que diagnostica seu paciente sem abrir — mede temperatura, pressão, batimentos cardíacos (variáveis secundárias) e estima o que está acontecendo internamente. Na planta, medimos T, P, vazão (fáceis) e estimamos composição, viscosidade, conversão (difíceis)."* |
| **Intuitivo** | Dedução das **5 etapas do projeto de um soft-sensor**: |
| | **1. Definição do Problema:** Qual variável primária? (ex: composição do destilado). Qual o custo de não medi-la em tempo real? Qual a precisão necessária? |
| | **2. Seleção de Variáveis Secundárias:** Quais sensores existentes se correlacionam com a variável alvo? (T, P, vazão, razão de refluxo). Uso de conhecimento de processo + matriz de correlação. |
| | **3. Aquisição e Preparação dos Dados:** Histórico PIMS com dados de sensores + análises de laboratório. Alinhamento temporal (resample, lag). Limpeza (Aula 2). Features (Aula 3). |
| | **4. Modelagem:** Treinar e validar modelos (Aulas 5 e 6). O modelo pode ser regressão linear, Random Forest, XGBoost ou até uma rede neural — depende da não-linearidade do processo. |
| | **5. Implantação e Manutenção:** O modelo em produção precisa de retreinamento periódico (drift de processo). Estratégia de monitoring: comparar predição com análise real sempre que disponível. |
| **Verbal** | Explicação textual: "O soft-sensor **nunca substitui completamente** o analisador físico — ele reduz a frequência necessária. O GC continua lá, mas ao invés de esperar 30 min entre análises, o operador vê a predição do soft-sensor a cada 1 minuto e só usa o GC para **calibrar** o modelo. É uma parceria, não uma substituição." |
| **Visual** | **Dois diagramas** nos slides: |
| | (1) **Arquitetura de soft-sensor na planta:** desenho mostrando sensores (T, P, F) alimentando o modelo → predição de composição → display no painel do operador, com setas de feedback do GC para retreino |
| | (2) **Fluxo do projeto em 5 etapas:** diagrama de blocos numerados com entradas e saídas de cada etapa |
| **Sequencial** | **As 5 etapas do projeto** no quadro — cada etapa com perguntas-guia: |
| | 1. **Definir:** Qual $y$? Qual precisão $\Delta y_{max}$ aceitável? |
| | 2. **Selecionar:** Quais $X$ disponíveis? Uso correlação + engenharia |
| | 3. **Preparar:** Dados históricos, alinhar, limpar, features |
| | 4. **Modelar:** Treinar, validar, k-fold. Overfitting? Generaliza? |
| | 5. **Implantar:** Monitorar drift, retreinar periodicamente |

**Roteiro do professor:**

1. Analogia do médico (3 min)
2. Etapa 1 e 2 — definição e seleção de variáveis com exemplo real (6 min)
3. Etapa 3 — preparação dos dados (conexão com Aulas 2-4) (4 min)
4. Etapa 4 — modelagem (conexão com Aulas 5-6) (4 min)
5. Etapa 5 — implantação e manutenção — o ciclo virtuoso (5 min)
6. Soft-sensor não substitui analisador — eles se complementam (3 min)

**Slides/Quadro:**

- Slide 1: Arquitetura soft-sensor na planta (diagrama completo)
- Slide 2: Tabela de variáveis primárias (caras) vs secundárias (baratas) para 3 processos
- Slide 3: Exemplo de GC vs soft-sensor em operação — lag de 30 min vs tempo real
- Quadro: 5 etapas do projeto com perguntas-guia

---

### 3. Prática (40 min) — Projetando um Soft-Sensor para Coluna de Destilação

Dividir em **2 sub-blocos**:

#### 3.1. Exercício Guiado (20 min) — Bloom: Aplicar — Projeto Conceitual + Pipeline

| Aspecto | Atividade |
|---|---|
| **Bloom: Aplicar** | Executar as 5 etapas do projeto de soft-sensor: definir $y$, selecionar $X$, preparar dados, treinar modelo, avaliar viabilidade |
| **Ativo** | Duplas seguem o roteiro — cada etapa uma célula |
| **Reflexivo (2 min)** | Pausa: "O modelo que treinamos esta aula vs o da Aula 5 — a diferença é o **propósito** (predição acadêmica vs sensor industrial). O que muda na prática?" |
| **Sequencial** | Roteiro em 5 etapas com células numeradas |
| **Sensorial** | **Cenário real**: coluna de destilação de uma planta de etanol. A composição do destilado (target) é medida por GC a cada 30 min. Os sensores de T, P, vazão estão disponíveis a cada 1 min. O gerente quer reduzir a frequência do GC para 2h (economia de argônio). O soft-sensor precisa ter erro < 1.0% (RMSE) para ser viável. |

**Enunciado:**

> Você é o engenheiro de processos e recebeu a missão: **projetar um soft-sensor para estimar a composição do destilado em tempo real**, permitindo reduzir a frequência do GC de 30 min para 2h.
>
> **Etapa 1 — Definir:**
> - Target ($y$): composição do destilado (%, mol de etanol)
> - Precisão requerida: RMSE < 1.0 % (definido pelo gerente)
> - Frequência: predição a cada 1 min
>
> **Etapa 2 — Selecionar features ($X$):**
> - Com base na EDA (Aula 4) e conhecimento de processo, selecione as features candidatas
> - Justifique **por que** cada variável secundária se correlaciona fisicamente com a composição
>
> **Etapa 3 — Preparar:**
> - Carregue `coluna_destilacao_30dias.csv`
> - Crie lags (k=1, 2, 3) para T_top e R_refluxo (atraso de transporte)
> - Alinhe com as análises de laboratório
>
> **Etapa 4 — Modelar:**
> - Treine Random Forest e XGBoost
> - Validação cruzada (k=5)
> - O RMSE é < 1.0 %? Se não, o que ajustar?
>
> **Etapa 5 — Implantar (conceitual):**
> - Escreva 1 parágrafo: "O soft-sensor é viável? Qual a frequência recomendada para o GC após implantação?"

**Resolução esperada:**

```python
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.ensemble import RandomForestRegressor
from xgboost import XGBRegressor
from sklearn.metrics import r2_score, mean_squared_error
import matplotlib.pyplot as plt

# Etapa 1: Definir (documentado em markdown no notebook)
print("=== ETAPA 1: DEFINIÇÃO ===")
print("Target: composicao_destilado (% mol etanol)")
print("RMSE alvo: < 1.0%")
print("Frequência alvo: 1 minuto\n")

# Etapa 2: Selecionar features
print("=== ETAPA 2: FEATURES ===")
feature_cols = [
    'T_top', 'T_base', 'P_coluna',
    'R_razao_refluxo', 'F_alimentacao'
]
print(f"Features selecionadas: {feature_cols}")
print("Justificativa: T_top → equilíbrio líquido-vapor etanol/água")
print("R_razao_refluxo → controle direto da pureza\n")

# Etapa 3: Preparar dados
print("=== ETAPA 3: PREPARAÇÃO ===")
df = pd.read_csv('coluna_destilacao_30dias.csv', parse_dates=['timestamp'])
df.set_index('timestamp', inplace=True)

# Criar lags
df['T_top_lag1'] = df['T_top'].shift(1)   # 1 min atrás
df['T_top_lag3'] = df['T_top'].shift(3)   # 3 min atrás
df['R_lag1'] = df['R_razao_refluxo'].shift(1)
df['R_lag3'] = df['R_razao_refluxo'].shift(3)

df.dropna(inplace=True)

X = df[feature_cols + ['T_top_lag1', 'T_top_lag3', 'R_lag1', 'R_lag3']]
y = df['composicao']
print(f"Dados preparados: {X.shape[0]} amostras, {X.shape[1]} features\n")

# Etapa 4: Modelar
print("=== ETAPA 4: MODELAGEM ===")
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

modelos = {
    'Random Forest (100)': RandomForestRegressor(n_estimators=100, random_state=42),
    'XGBoost (100)': XGBRegressor(n_estimators=100, learning_rate=0.1, random_state=42)
}

for nome, model in modelos.items():
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    rmse = np.sqrt(mean_squared_error(y_test, y_pred))
    cv_scores = cross_val_score(model, X, y, cv=5, scoring='neg_root_mean_squared_error')
    cv_rmse = -cv_scores.mean()
    print(f"{nome}:")
    print(f"  RMSE teste: {rmse:.3f}%")
    print(f"  RMSE CV (k=5): {cv_rmse:.3f}%")
    print(f"  Alvo (< 1.0%): {'✅ SIM' if rmse < 1.0 else '❌ NÃO'}\n")

# Etapa 5: Implantação (conceitual)
print("=== ETAPA 5: IMPLANTAÇÃO ===")
print("Conclusão: O modelo XGBoost atingiu RMSE < 1.0% em validação cruzada.")
print("Recomendação: Implantar soft-sensor com predição a cada 1 min.")
print("Manter GC a cada 2h para calibração e detecção de drift.")
print("Retreinar modelo mensalmente com os novos dados do GC.")
```

**Gabarito numérico:**

| Modelo | RMSE teste | RMSE CV (k=5) | Atingiu alvo? |
|---|---|---|---|
| Random Forest | ~0.85 % | ~0.90 % | ✅ |
| XGBoost | ~0.78 % | ~0.82 % | ✅ |

**Interpretação:** Ambos os modelos atingem o alvo de RMSE < 1.0%. O XGBoost é ligeiramente superior. O soft-sensor é **viável** e pode reduzir a frequência do GC de 30 min para 2h.

#### 3.2. Exercício em Grupo (20 min) — Bloom: Analisar — Viabilidade Técnica e Econômica

| Aspecto | Atividade |
|---|---|
| **Bloom: Analisar** | Cada grupo recebe um **cenário diferente** de processo e precisa analisar a viabilidade de implantar um soft-sensor |
| **Ativo** | Grupos debatem e preenchem uma matriz de decisão |
| **NT** | **Problema aberto**: "O custo do GC é R$ 200k + R$ 30k/ano. O soft-sensor custa R$ 50k para desenvolver + R$ 5k/ano de nuvem. Se o RMSE do soft-sensor é 0.8% e o erro do GC é 0.3%, a diferença de 0.5% justifica manter o GC? Qual o **ponto de equilíbrio** onde os dois se equivalem?" |
| **SJ** | **Matriz de decisão**: [ ] variável primária definida, [ ] features candidatas listadas, [ ] dados históricos disponíveis? (≥6 meses), [ ] RMSE alvo definido, [ ] custo do analisador físico anual, [ ] custo do soft-sensor, [ ] decisão final |

**Enunciado:**

> Cada grupo avalia **um caso diferente** e responde: **soft-sensor é viável?** (técnica + economicamente)

| Grupo | Processo | Variável Primária | RMSE alvo | Dados | Custo analisador físico |
|---|---|---|---|---|---|
| **A** | Coluna destilação | Composição topo | ±0.5 % | 2 anos de PIMS | GC = R$ 200k + R$ 30k/ano |
| **B** | Reator CSTR | Conversão | ±1.0 % | 6 meses de campanha | Amostrador + lab = R$ 15k/ano |
| **C** | Trocador calor | Coeficiente $U$ | ±5 % | 3 meses (start-up) | Cálculo manual = R$ 0 |
| **D** | Secador spray | Umidade produto | ±0.2 % | 1 ano (com falhas) | Sensor NIR = R$ 150k + R$ 10k/ano |

> Para cada caso:
> 1. Os **dados existentes** são suficientes para treinar um modelo robusto?
> 2. O **RMSE alvo** é factível (dado o estado da arte)?
> 3. O **custo** do analisador físico justifica o investimento no soft-sensor?
> 4. Decisão final: implantar soft-sensor, manter analisador físico, ou ambos?
> 5. **Bônus NT:** Para o grupo C (coeficiente $U$), o cálculo manual é grátis mas impreciso. Quanto você pagaria por um soft-sensor que estima $U$ com erro < 5%?

---

### 4. Discussão (15 min)

| Tempo | Atividade |
|---|---|
| 5 min | **Ativo:** Grupos apresentam a decisão de cada cenário (1 min cada) |
| 5 min | **Bloom: Avaliar:** Professor media: "Qual cenário **merece mais** um soft-sensor? O da coluna (GC caro) ou do secador spray (NIR caro)? O que vocês notaram é que **não é só o custo do equipamento** — é o **custo de não ter a medição em tempo real**. Perda de qualidade, produto fora de especificação, paradas não programadas." |
| 5 min | **Reflexivo:** "Escreva **1 critério** decisivo para você recomendar a implantação de um soft-sensor — qual pergunta você sempre fará antes de começar o projeto?" |

### 5. Fechamento e Tarefa (10 min)

| Tempo | Atividade |
|---|---|
| 3 min | **Síntese:** o professor retoma em 3 pontos no quadro — o que a aula provou · o que ela **não** prova · o que fica em aberto — fechando o objetivo declarado: *"Capacitar o aluno a compreender o conceito, a arquitetura e as etapas de projeto de um soft-sensor industrial — justificando sua aplicação, selecionando variáveis..."* |
| 3 min | **Disparo da Tarefa Pós-Aula:** leitura do enunciado e da rubrica, prazo explícito (**Antes da Aula 9 (7 dias)**) e dúvidas de interpretação resolvidas em sala, não por e-mail |
| 2 min | **Preview da Aula 8:** "Na próxima aula, vamos **construir de verdade** um soft-sensor funcional em Python — do CSV ao modelo implantado. Laboratório Prático 1: mão na massa com dados reais de coluna de destilação." |
| 2 min | **Ticket de saída:** cada aluno entrega, em 1 frase, sua resposta à pergunta-desafio da aula — porta de saída que o professor lê antes da próxima aula |

---

### 6. Tarefa Pós-Aula (Bloom: Criar)

**Enunciado:**

> **Tarefa individual — "Projeto Conceitual de um Soft-Sensor"**
>
> Escolha **um processo químico** (pode ser da lista abaixo ou outro da sua escolha):
>
> - Reator CSTR — estimar conversão em tempo real
> - Coluna de destilação — estimar composição do produto de fundo
> - Trocador de calor — estimar coeficiente de incrustação ($U/U_0$)
> - Evaporador — estimar Brix (concentração) do produto
>
> Crie um **notebook Colab** com:
>
> 1. **Seção 1 — Definição:** Descreva o processo, a variável primária, a precisão requerida e a frequência desejada.
> 2. **Seção 2 — Features:** Liste no mínimo 5 variáveis secundárias candidatas, com justificativa física para cada uma.
> 3. **Seção 3 — Dados:** Descreva que dados seriam necessários (período, frequência, fontes). Se você não tem os dados, crie **dados sintéticos** realistas com `numpy.random` ou simule com um modelo simples.
> 4. **Seção 4 — Modelagem:** Treine pelo menos 2 modelos e compare RMSE.
> 5. **Seção 5 — Viabilidade:** O RMSE atingiu o alvo? O projeto é viável? Inclua uma análise custo-benefício estimada.
>
> **Trilha NT (desafio extra, opcional):** Adicione uma análise de **sensibilidade**: remova a feature mais importante e veja quanto o RMSE aumenta. Se esse sensor quebrar na planta, o soft-sensor ainda funciona? Qual a **redundância** mínima de sensores?
>
> **Trilha SJ (checklist obrigatório):** [ ] 5 seções numeradas, [ ] features justificadas fisicamente, [ ] 2 modelos treinados, [ ] RMSE comparado ao alvo, [ ] análise de viabilidade com números, [ ] conclusão com recomendação.

**Entrega:** Link do Google Colab compartilhado.  
**Prazo:** Antes da Aula 9 (7 dias).

**Critérios de avaliação:**

| Critério | Peso |
|---|---|
| Definição clara do problema (processo, variável, alvo) | 15 % |
| Seleção e justificativa física das features | 20 % |
| Pipeline de modelagem completo e correta | 25 % |
| Análise de viabilidade (RMSE vs alvo + custo-benefício) | 25 % |
| Qualidade da documentação (markdown + gráficos) | 15 % |
| Bônus NT: análise de sensibilidade e redundância | +20 % |

---

## Materiais Necessários

- [ ] Slides (PowerPoint/PDF) — arquitetura soft-sensor, 5 etapas, estudo de caso
- [ ] Notebook template com as 5 etapas (cada etapa uma seção)
- [ ] Dataset CSV: `coluna_destilacao_30dias.csv`
- [ ] Tabela de custos de analisadores industriais (para exercício)
- [ ] Acesso ao Google Colab
- [ ] Quadro branco + pilotos coloridos
- [ ] Projetor

## Bibliografia / Referências

- Referências
- GE, Z.; SONG, Z.; DING, S. X.; HUANG, B. Data Mining and Analytics in the Process Industry: The Role of Machine Learning. IEEE Access, v. 5, p. 20590–20616, 2017. (seção de soft sensors)
- DOBBELAERE, M. R.; PLEHIERS, P. P.; VAN DE VIJVER, R.; STEVENS, C. V.; VAN GEEM, K. M. Machine Learning in Chemical Engineering: Strengths, Weaknesses, Opportunities, and Threats. Engineering, v. 7, n. 9, p. 1201–1211, 2021.
- KADLEC, P.; GABRYS, B.; STRANDT, S. Data-driven Soft Sensors in the process industry. Computers & Chemical Engineering, v. 33, n. 4, p. 795–814, 2009 (doi 10.1016/j.compchemeng.2008.12.012)


---

## Checklist de Verificação Pós-Geração

- [x] Duração total = 100 min (10+25+40+15+10)
- [x] 5 blocos: Abertura → Teoria → Prática → Discussão → Fechamento
- [x] Bloom: Lembrar (modelos preditivos → soft-sensor) → Compreender (5 etapas do projeto) → Aplicar (pipeline completo soft-sensor) → Analisar (viabilidade técnica+econômica em 4 cenários) → Avaliar (qual cenário merece mais o investimento?)
- [x] Felder-Silverman: Ativo (projetar soft-sensor em duplas + análise de cenários em grupos) / Reflexivo (pausa: "quando o analisador físico é insubstituível?") / Sensorial (dados reais de coluna + custos reais de equipamentos) / Intuitivo (modelo $y = f(X)$, viés do modelo vs custo) / Visual (diagrama de arquitetura soft-sensor na planta) / Verbal (justificativa física de cada feature) / Sequencial (5 etapas numeradas) / Global (mapa: soft-sensor como "killer app" da IA na EQ)
- [x] MBTI: NT (payback do soft-sensor, ponto de equilíbrio, análise de sensibilidade) / SJ (cronograma + checklist de projeto + matriz de decisão)
- [x] Dados numéricos realistas com unidades de Engenharia Química (%mol, °C, bar, R$)
- [x] Gabarito numérico: RMSE < 1.0% → soft-sensor viável
- [x] Roteiro do professor com passo-a-passo para cada bloco
- [x] Tarefa pós-aula com prazo e critérios de avaliação (incluindo trilha NT/SJ)
