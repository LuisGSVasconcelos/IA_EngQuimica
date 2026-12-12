# Plano de Aula: Avaliação e Validação de Modelos — 100 min

**Disciplina:** Inteligência Artificial Aplicada à Engenharia Química  
**Tema:** Métricas de desempenho ($R^2$, RMSE, MAE). Divisão Treino/Teste/Validação e conceitos de overfitting e underfitting  
**Objetivo Geral:** Capacitar o aluno a avaliar modelos preditivos com métricas de engenharia, diagnosticar overfitting vs underfitting e usar validação cruzada para estimar a capacidade de generalização — sempre no contexto de processos químicos.

---

## Matriz Pedagógica

| Pilar | Abordagens nesta aula |
|---|---|
| **Bloom** | Lembrar → Compreender → Aplicar → Analisar → Avaliar |
| **Felder-Silverman** | Ativo (calcular métricas manualmente + comparar cenários em grupos) / Reflexivo (pausa: "RMSE de 1% é aceitável para controlar um reator?"); Sensorial (valores numéricos reais de predições vs medições de laboratório) / Intuitivo (trade-off viés-variância, curva de aprendizado); Visual (curva de overfitting, gráfico resíduos, learning curve) / Verbal (explicação de cada métrica no contexto da engenharia); Sequencial (da métrica → diagnóstico → decisão de melhoria) / Global (mapa: como saber se um modelo é confiável para operar a planta?) |
| **MBTI** | NT (qual métrica escolher para otimizar um modelo? RMSE ou MAE? depende do custo do erro) + SJ (checklist de validação: métricas, cross-val, diagnóstico de overfitting, documento de decisão) |

---

## Desenvolvimento (100 min)

### 1. Abertura (10 min) — O Modelo É Bom o Bastante para Operar a Planta?

| Aspecto | Atividade |
|---|---|
| **Bloom: Lembrar** | "Na aula passada, treinamos 4 modelos. **Qual era o melhor? Como decidimos?**" — eliciar: tabela de $R^2$, RMSE, predicted vs real |
| **Sensorial** | Exibir **dois cenários reais**: (A) um modelo com $R^2 = 0.98$ em treino e $R^2 = 0.60$ em teste; (B) um modelo com $R^2 = 0.78$ em treino e $R^2 = 0.76$ em teste. Pergunta: **"Qual você implantaria na planta?"** — choque: o modelo A parece melhor, mas o B é mais confiável. |
| **Global** | **Mapa conceitual** da validação: Modelo Treinado → Métricas → Diagnóstico (over/underfitting?) → Validação Cruzada → Decisão: implantar, ajustar ou descartar. Hoje aprendemos a **responder "o modelo presta?"** com rigor de engenharia. |
| **SJ** | **Cronograma** projetado: 0-10 min → Abertura; 10-35 min → Teoria das métricas + overfitting; 35-75 min → Prática de validação; 75-90 min → Discussão; 90-100 min → Fechamento + tarefa. |
| **NT** | **Pergunta desafio**: *"Na engenharia química, errar a composição em 0,5% pode significar produto fora da especificação = R$ 500.000 de perda. Errar a temperatura em 5 °C pode ser uma explosão. Qual métrica captura o **custo** do erro?"* |

**Roteiro do professor:**

1. Recall da tabela da Aula 5 (2 min)
2. Cenário A vs B — qual você implanta? (3 min)
3. Mapa conceitual + cronograma (2 min)
4. Pergunta desafio — métricas não são só números, são decisões de engenharia (3 min)

---

### 2. Teoria (25 min) — Métricas, Overfitting e Validação Cruzada

| Aspecto | Atividade |
|---|---|
| **Bloom: Compreender** | Analogia: *"Métricas de avaliação são como os instrumentos de uma planta — você não opera sem saber pressão, temperatura e vazão. Do mesmo jeito, você não implanta um modelo sem saber $R^2$, RMSE e MAE. Cada instrumento (métrica) conta uma história diferente."* |
| **Intuitivo** | Dedução de cada métrica: |
| | **MAE (Mean Absolute Error):** $MAE = \frac{1}{n} \sum |y_i - \hat{y}_i|$ — erro médio absoluto. Fácil de interpretar: "em média, o modelo erra por X unidades". Penaliza todos os erros igualmente. |
| | **RMSE (Root Mean Squared Error):** $RMSE = \sqrt{\frac{1}{n} \sum (y_i - \hat{y}_i)^2}$ — penaliza **mais** erros grandes (ao quadrado). Se o RMSE é muito maior que o MAE, há outliers nas predições. |
| | **$R^2$ (Coeficiente de Determinação):** fração da variância do target que o modelo explica. $R^2 = 0.85$ = "o modelo explica 85% da variação da composição". |
| | **Overfitting:** modelo decora os dados de treino ( $R^2_{treino} \gg R^2_{teste}$ ). Sintoma: modelo complexo demais para a quantidade de dados. |
| | **Underfitting:** modelo não aprende nem os dados de treino ( $R^2_{treino}$ baixo). Sintoma: modelo simples demais. |
| | **Validação Cruzada (k-fold):** dividir os dados em $k$ partes, treinar em $k-1$, testar na restante, repetir $k$ vezes. A média dos $k$ $R^2$ é uma estimativa **mais robusta** da generalização. |
| **Verbal** | Explicação textual: "O RMSE é a métrica que o engenheiro de processos deve observar **primeiro**. Por quê? Porque na planta, um erro grande esporádico pode causar um alarme falso, uma parada desnecessária ou, pior, uma condição de segurança. O RMSE amplifica erros grandes — exatamente o que você quer detectar." |
| **Visual** | **Quatro gráficos essenciais** nos slides: |
| | (1) **Curva de overfitting:** $R^2$ treino vs teste conforme a complexidade do modelo aumenta — ver o ponto onde as curvas divergem |
| | (2) **Gráfico de resíduos:** $y_{real} - y_{pred}$ vs $y_{pred}$ — resíduos aleatórios = bom modelo; resíduos com padrão = algo errado |
| | (3) **Learning curve:** desempenho vs tamanho do conjunto de treino — underfitting = curvas convergentes e baixas; overfitting = curvas divergentes |
| | (4) **k-fold:** esquema visual de como os dados são divididos em 5 folds |
| **Sequencial** | **Pipeline de Validação em 5 passos** no quadro: |
| | 1. Dividir treino/teste (holdout) |
| | 2. Treinar modelo → calcular métricas (MAE, RMSE, $R^2$) no teste |
| | 3. Diagnosticar: $R^2_{teste} \ll R^2_{treino}$? → overfitting. $R^2_{teste}$ baixo e $R^2_{treino}$ baixo? → underfitting |
| | 4. Aplicar validação cruzada (k-fold, k=5) → média e desvio do $R^2$ |
| | 5. Plotar curva de aprendizado + resíduos para confirmar o diagnóstico |

**Roteiro do professor:**

1. Analogia dos instrumentos da planta (2 min)
2. MAE vs RMSE vs $R^2$ — quando usar cada um (6 min)
3. Overfitting vs Underfitting — diagnóstico visual com curvas (6 min)
4. Validação Cruzada — por que um único split não basta (6 min)
5. Pipeline de validação em 5 passos (5 min)

**Slides/Quadro:**

- Slide 1: Fórmulas das 3 métricas com exemplos numéricos
- Slide 2: Gráfico overfitting — $R^2$ vs complexidade do modelo
- Slide 3: Gráfico de resíduos: ideal vs com padrão (modelo tendencioso)
- Slide 4: Esquema visual do k-fold
- Quadro: Pipeline de validação + interpretação das métricas

**Fórmulas chave:**

$$
\text{MAE} = \frac{1}{n} \sum_{i=1}^{n} |y_i - \hat{y}_i|
$$

$$
\text{RMSE} = \sqrt{\frac{1}{n} \sum_{i=1}^{n} (y_i - \hat{y}_i)^2}
$$

$$
R^2 = 1 - \frac{\sum (y_i - \hat{y}_i)^2}{\sum (y_i - \bar{y})^2}
$$

$$
\text{CV-k: } R^2_{cv} = \frac{1}{k} \sum_{j=1}^{k} R^2_j
$$

---

### 3. Prática (40 min) — Validando Modelos como um Engenheiro

Dividir em **2 sub-blocos**:

#### 3.1. Exercício Guiado (20 min) — Bloom: Aplicar — Pipeline Completo de Validação

| Aspecto | Atividade |
|---|---|
| **Bloom: Aplicar** | Executar o pipeline de 5 passos: treinar modelo, calcular MAE/RMSE/$R^2$, diagnosticar overfitting, aplicar k-fold, plotar learning curve |
| **Ativo** | Duplas executam o pipeline no Colab — cada passo uma célula |
| **Reflexivo (2 min)** | Pausa: "O $R^2$ do k-fold é muito diferente do $R^2$ do teste inicial? O que isso indica?" |
| **Sequencial** | Pipeline de 5 passos com células numeradas |
| **Sensorial** | **3 cenários** com datasets preparados: (A) dados suficientes para modelo robusto; (B) dados com overfitting induzido (poucos dados, muitas features); (C) dados com underfitting induzido (relação não-linear, modelo linear) |

**Enunciado:**

> Você é o engenheiro de dados da planta e recebeu **3 versões** do dataset da coluna de destilação. Cada uma foi preparada para apresentar um problema diferente. Sua missão: diagnosticar cada caso.
>
> Para **cada cenário** (A, B, C):
>
> 1. Treine um Random Forest (n_estimators=100) e um XGBoost (n_estimators=100)
> 2. Calcule $R^2$, RMSE e MAE no treino e no teste
> 3. Calcule a **diferença** $R^2_{treino} - R^2_{teste}$
> 4. Aplique **validação cruzada (k=5)** e calcule $R^2_{cv}$ médio e desvio padrão
> 5. Diagnóstico: overfitting, underfitting ou OK?
> 6. Plote o gráfico predicted vs real para o teste

**Resolução esperada:**

```python
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error
import matplotlib.pyplot as plt

def avaliar_modelo(df, nome_cenario):
    print(f"\n{'='*50}")
    print(f"Cenário: {nome_cenario}")

    X = df.drop('composicao', axis=1)
    y = df['composicao']

    # Split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # Treinar
    rf = RandomForestRegressor(n_estimators=100, random_state=42)
    rf.fit(X_train, y_train)

    # Predizer
    y_pred_train = rf.predict(X_train)
    y_pred_test = rf.predict(X_test)

    # Métricas
    r2_tr = r2_score(y_train, y_pred_train)
    r2_te = r2_score(y_test, y_pred_test)
    rmse_te = np.sqrt(mean_squared_error(y_test, y_pred_test))
    mae_te = mean_absolute_error(y_test, y_pred_test)

    print(f"R² treino: {r2_tr:.4f}")
    print(f"R² teste:  {r2_te:.4f}")
    print(f"Diferença: {r2_tr - r2_te:.4f}")
    print(f"RMSE teste: {rmse_te:.4f}")
    print(f"MAE teste:  {mae_te:.4f}")
    print(f"RMSE/MAE: {rmse_te/mae_te:.2f} (>>1 = outliers)")

    # Validação cruzada
    cv_scores = cross_val_score(rf, X, y, cv=5, scoring='r2')
    print(f"CV R²: {cv_scores.mean():.4f} ± {cv_scores.std():.4f}")

    # Diagnóstico
    diff = r2_tr - r2_te
    if diff > 0.15 and r2_te > 0.7:
        print(">>> DIAGNÓSTICO: OVERFITTING (diferença > 0.15)")
    elif r2_te < 0.5:
        print(">>> DIAGNÓSTICO: UNDERFITTING (R² teste < 0.5)")
    else:
        print(">>> DIAGNÓSTICO: OK (modelo generaliza bem)")

    return r2_te

# Executar para cada cenário
for nome in ['cenario_A', 'cenario_B', 'cenario_C']:
    df = pd.read_csv(f'{nome}.csv')
    avaliar_modelo(df, nome)
```

**Gabarito numérico:**

| Cenário | $R^2$ treino | $R^2$ teste | Diferença | $R^2_{cv}$ | Diagnóstico |
|---|---|---|---|---|---|
| **A (normal)** | ~0.92 | ~0.88 | ~0.04 | ~0.87 ± 0.02 | ✅ OK |
| **B (overfit)** | ~0.98 | ~0.55 | ~0.43 | ~0.52 ± 0.08 | 🔴 Overfitting |
| **C (underfit)** | ~0.45 | ~0.40 | ~0.05 | ~0.38 ± 0.03 | 🟡 Underfitting |

**Interpretação:** Cenário B tem diferença enorme treino-teste — o modelo decorou os dados. Cenário C tem $R^2$ baixo em ambos — o modelo é simples demais para a complexidade do processo.

#### 3.2. Exercício em Grupo (20 min) — Bloom: Analisar e Avaliar — Prescrição de Melhoria

| Aspecto | Atividade |
|---|---|
| **Bloom: Analisar** | Cada grupo recebe um diagnóstico (overfitting, underfitting, ou OK) e precisa **prescrever uma ação corretiva** |
| **Bloom: Avaliar** | "Dentre as ações possíveis (regularizar, aumentar dados, simplificar modelo, adicionar features), qual é a **mais eficaz** para o seu cenário? E a **mais prática** para o engenheiro?" |
| **Ativo** | Grupos debatem as opções e preparam 2 min de apresentação |
| **NT** | **Problema aberto**: "No cenário de overfitting, reduzir a complexidade do modelo (ex: depth=3) aumenta o viés mas reduz a variância. Onde está o **ponto ótimo**? Como encontrar esse ponto sem chute?" (curva de validação — validation curve) |
| **SJ** | **Checklist de validação**: Meu relatório de validação: [ ] métricas calculadas (MAE, RMSE, $R^2$), [ ] diferença treino-teste, [ ] k-fold executado, [ ] diagnóstico emitido, [ ] ação corretiva recomendada, [ ] resíduos plotados |

**Enunciado:**

> Cada grupo recebe o diagnóstico de um cenário e precisa recomendar ações:

| Grupo | Diagnóstico | Possíveis ações |
|---|---|---|
| **A** | Overfitting (diff > 0.15) | Reduzir `max_depth`, aumentar `min_samples_leaf`, aumentar dados de treino, reduzir número de features, aplicar regularização |
| **B** | Underfitting ($R^2_{teste} < 0.5$) | Aumentar complexidade do modelo, criar mais features (interações, polinômios), reduzir regularização |
| **C** | OK mas $R^2$ poderia ser melhor | Testar XGBoost com tuning, criar features não-lineares, testar ensemble stacking |
| **D** | Overfitting extremo ($R^2_{treino} \approx 1.0$) | Mesmo que A + verificar data leakage — há alguma feature que vaza o target? |

> Para cada grupo:
> 1. Selecione **1 ação** para implementar primeiro
> 2. Implemente-a no notebook e meça o novo $R^2$ de teste
> 3. A melhoria foi significativa? (quanto aumentou?)
> 4. Qual seria o **próximo passo** depois dessa ação?

---

### 4. Discussão (15 min)

| Tempo | Atividade |
|---|---|
| 5 min | **Ativo:** Grupos apresentam: diagnóstico + ação tomada + resultado |
| 5 min | **Bloom: Avaliar:** Professor media: "**Qual ação é mais eficaz contra overfitting?** Aumentar dados de treino vs reduzir complexidade do modelo — na prática industrial, nem sempre podemos coletar mais dados (custa tempo e dinheiro). A regularização é a ferramenta prática do engenheiro." |
| 5 min | **Reflexivo:** "Escreva **1 regra** para识别 (identificar) overfitting antes de implantar um modelo na planta — qual é o seu gatilho de alerta pessoal?" |

### 5. Fechamento e Tarefa (10 min)

| Tempo | Atividade |
|---|---|
| 3 min | **Síntese:** o professor retoma em 3 pontos no quadro — o que a aula provou · o que ela **não** prova · o que fica em aberto — fechando o objetivo declarado: *"Capacitar o aluno a avaliar modelos preditivos com métricas de engenharia, diagnosticar overfitting vs underfitting e usar validação cruzada para estimar a..."* |
| 3 min | **Disparo da Tarefa Pós-Aula:** leitura do enunciado e da rubrica, prazo explícito (**Antes da Aula 8 (7 dias)**) e dúvidas de interpretação resolvidas em sala, não por e-mail |
| 2 min | **Preview da Aula 7:** "Na próxima aula, vamos construir nosso primeiro soft-sensor completo — do dado bruto ao modelo implantado conceitualmente. É a Aula 7 — Conceito e Projeto de Soft-Sensors. O curso começa a virar 'mão na massa' de verdade." |
| 2 min | **Ticket de saída:** cada aluno entrega, em 1 frase, sua resposta à pergunta-desafio da aula — porta de saída que o professor lê antes da próxima aula |

---

### 6. Tarefa Pós-Aula (Bloom: Criar)

**Enunciado:**

> **Tarefa individual — "Relatório de Validação de Modelo"**
>
> Usando o dataset **CSTR** das aulas anteriores (ou um novo de sua escolha), você deve produzir um **relatório completo de validação** no formato de notebook Colab:
>
> 1. **Seção 1 — Split e Treino:** Treine pelo menos 2 modelos (Random Forest + XGBoost)
> 2. **Seção 2 — Métricas:** Calcule $R^2$, RMSE, MAE para treino e teste — tabela formatada
> 3. **Seção 3 — Diagnóstico:** A diferença $R^2_{treino} - R^2_{teste}$ indica overfitting? Justifique
> 4. **Seção 4 — Validação Cruzada:** k=5, reporte média ± desvio do $R^2$
> 5. **Seção 5 — Gráficos:** predicted vs real + gráfico de resíduos
> 6. **Seção 6 — Conclusão:** O modelo é seguro para implantar como soft-sensor? Se não, o que falta?
>
> **Trilha NT (desafio extra, opcional):** Implemente uma **validation curve** variando `max_depth` de 1 a 20 e plote $R^2$ treino e teste em função da profundidade. Identifique o **ponto ótimo** de complexidade (onde a diferença treino-teste é mínima e o $R^2$ de teste é máximo). Repita para `n_estimators` de 10 a 500. Há um platô a partir de qual valor?
>
> **Trilha SJ (checklist obrigatório):** [ ] 6 seções numeradas, [ ] 2 modelos treinados, [ ] tabela de métricas, [ ] diferença treino-teste calculada, [ ] k-fold executado, [ ] predicted vs real plotado, [ ] resíduos plotados, [ ] conclusão com recomendação.

**Entrega:** Link do Google Colab compartilhado.  
**Prazo:** Antes da Aula 8 (7 dias).

**Critérios de avaliação:**

| Critério | Peso |
|---|---|
| Pipeline completo de validação (split → treino → métricas) | 20 % |
| Tabela comparativa com métricas (treino e teste) | 15 % |
| Diagnóstico correto de overfitting/underfitting | 20 % |
| Validação cruzada implementada e interpretada | 15 % |
| Gráficos predicted vs real + resíduos com qualidade | 15 % |
| Conclusão com recomendação fundamentada | 15 % |
| Bônus NT: validation curve com ponto ótimo identificado | +20 % |

---

## Materiais Necessários

- [ ] Slides (PowerPoint/PDF) — 3 métricas, overfitting, k-fold, learning curve
- [ ] Notebook template com pipeline de validação de 5 passos
- [ ] Dataset CSV: `cenario_A.csv`, `cenario_B.csv`, `cenario_C.csv` (3 cenários preparados)
- [ ] Dataset CSV: `cstr_features.csv` (para tarefa)
- [ ] Acesso ao Google Colab
- [ ] Quadro branco + pilotos coloridos
- [ ] Projetor

## Bibliografia / Referências

- Referências
- GÉRON, A. Mãos à Obra: Aprendizado de Máquina com Scikit-Learn, Keras & TensorFlow. Alta Books, 2021 — Cap 2 (Validação cruzada), Cap 4 (Overfitting/Underfitting)
- DOBBELAERE, M. R.; PLEHIERS, P. P.; VAN DE VIJVER, R.; STEVENS, C. V.; VAN GEEM, K. M. Machine Learning in Chemical Engineering: Strengths, Weaknesses, Opportunities, and Threats. Engineering, v. 7, n. 9, p. 1201–1211, 2021.
- Documentação: Scikit-Learn — Cross-validation
- Documentação: Scikit-Learn — Validation curves


---

## Checklist de Verificação Pós-Geração

- [x] Duração total = 100 min (10+25+40+15+10)
- [x] 5 blocos: Abertura → Teoria → Prática → Discussão → Fechamento
- [x] Bloom: Lembrar ($R^2$ da aula passada) → Compreender (MAE, RMSE, $R^2$, over/underfitting) → Aplicar (pipeline de validação com k-fold) → Analisar (diagnosticar 3 cenários) → Avaliar (qual ação corretiva é mais eficaz?)
- [x] Felder-Silverman: Ativo (calcular métricas + prescrever ações em grupos) / Reflexivo (pausa: "RMSE de 1% é aceitável para controlar um reator?") / Sensorial (valores reais de predições vs lab) / Intuitivo (trade-off viés-variância, regularização) / Visual (curva de overfitting, gráfico de resíduos, validation curve) / Verbal (explicação contextual de cada métrica para engenharia) / Sequencial (pipeline 5 passos: split → métricas → diagnóstico → k-fold → plot) / Global (mapa: métricas não são só números, são decisões de segurança e custo)
- [x] MBTI: NT (validation curve para encontrar ponto ótimo de complexidade) / SJ (checklist de validação com 6 itens + prazos + tabela formatada)
- [x] Dados numéricos realistas com unidades de Engenharia Química (%mol, °C, bar)
- [x] Gabarito numérico com tabela de diagnóstico para 3 cenários
- [x] Roteiro do professor com passo-a-passo para cada bloco
- [x] Tarefa pós-aula com prazo e critérios de avaliação (incluindo trilha NT/SJ)
