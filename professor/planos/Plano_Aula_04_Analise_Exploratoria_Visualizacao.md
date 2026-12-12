# Plano de Aula: Análise Exploratória e Visualização (EDA) — 100 min

**Disciplina:** Inteligência Artificial Aplicada à Engenharia Química  
**Tema:** Identificação de correlações entre variáveis de processo (temperatura, pressão, vazão) usando Seaborn e Matplotlib  
**Objetivo Geral:** Capacitar o aluno a explorar visualmente bases de dados industriais usando Seaborn e Matplotlib — identificando distribuições, correlações, anomalias visuais e contando a história do processo através dos gráficos.

---

## Matriz Pedagógica

| Pilar | Abordagens nesta aula |
|---|---|
| **Bloom** | Lembrar → Compreender → Aplicar → Analisar → Avaliar |
| **Felder-Silverman** | Ativo (duplas exploram gráficos interativamente) / Reflexivo (pausa: "qual gráfico revelou algo que você não esperava?"); Sensorial (dados reais de planta com correlações físicas conhecidas) / Intuitivo (matriz de correlação, conceito de $R^2$); Visual (EDA é VISUAL por definição — pairplot, heatmap, boxplot, KDE) / Verbal (anotação dos gráficos com interpretações textuais); Sequencial (roteiro de EDA: univariada → bivariada → multivariada) / Global (mapa: a EDA como "radiografia" do processo antes da modelagem) |
| **MBTI** | NT (descobrir correlações não óbvias entre variáveis — "e se...?") + SJ (checklist de EDA: quais gráficos gerar em ordem + formato do relatório) |

---

## Desenvolvimento (100 min)

### 1. Abertura (10 min) — Uma Imagem Vale Mil Dados

| Aspecto | Atividade |
|---|---|
| **Bloom: Lembrar** | "Na aula passada, criamos features. **Como saber se uma feature é realmente útil antes de treinar um modelo?**" — eliciar: gráficos, correlação, intuição física |
| **Sensorial** | Exibir **dois cenários** lado a lado: (A) tabela com 500 linhas × 8 colunas de números crus; (B) pairplot + heatmap dos mesmos dados. Pergunta: "Em qual você consegue identificar rapidamente que T_reator e conversão são correlacionadas?" |
| **Global** | **Mapa conceitual** da EDA no fluxo de modelagem: Dados Limpos (Aula 2) → Features (Aula 3) → **EDA (Aula 4)** → ML (Aula 5). A EDA é o "Raio-X" dos dados — sem ela, você modela no escuro. |
| **SJ** | **Cronograma** projetado: 0-10 min → Abertura; 10-35 min → Teoria dos gráficos; 35-75 min → EDA prática no Colab; 75-90 min → Discussão; 90-100 min → Fechamento + tarefa. |
| **NT** | **Pergunta desafio**: *"Se o heatmap mostra correlação zero entre pressão e temperatura, mas a termodinâmica diz que P e T estão relacionadas (gás ideal), o que está errado? Dados? Feature? Escala?"* |

**Roteiro do professor:**

1. Recall das aulas anteriores — feature engineering (2 min)
2. Tabela vs gráficos — "onde você vê o padrão mais rápido?" (3 min)
3. Mapa conceitual: EDA como raio-X do processo (2 min)
4. Pergunta desafio NT — ativar pensamento crítico sobre dados vs física (3 min)

---

### 2. Teoria (25 min) — O Kit de Ferramentas da EDA

| Aspecto | Atividade |
|---|---|
| **Bloom: Compreender** | Analogia: *"EDA é como a leitura dos instrumentos de uma planta antes de tomar uma decisão. Você não ajusta uma válvula sem olhar os manômetros e termômetros — e não constrói um modelo sem explorar os dados visualmente."* |
| **Intuitivo** | Dedução de cada tipo de gráfico e seu propósito: |
| | **Histograma + KDE:** "Como os dados se distribuem?" — distribuição normal? bimodal? (ex: dois regimes de operação) |
| | **Boxplot:** "Há outliers? A variável é simétrica?" — comparação entre variáveis com escalas diferentes |
| | **Gráfico de séries temporais:** "O comportamento ao longo do tempo é estacionário? Há tendência ou sazonalidade?" |
| | **Scatter plot + regressão:** "Duas variáveis têm relação linear?" — par a par |
| | **Pairplot (Seaborn):** Visão geral de todas as relações lineares — identificar correlações suspeitas |
| | **Heatmap de correlação:** "Qual o grau da relação?" — valores numéricos de $R$ |
| **Verbal** | Explicação textual: "O heatmap de correlação é o **mapa do tesouro** da EDA. Cada célula é o coeficiente de Pearson $R$ entre duas variáveis. $R > 0.7$ = relação forte (investigue); $R < 0.3$ = relação fraca (talvez descartável). Mas cuidado: $R$ mede **relação linear** — duas variáveis podem ter relação não-linear forte e $R$ baixo." |
| **Visual** | **Galeria de gráficos** nos slides, cada um com exemplo real de processo: |
| | (1) Histograma bimodal de vazão — dois regimes de produção |
| | (2) Boxplot comparando temperatura em 3 turnos diferentes |
| | (3) Scatter T vs conversão com reta de regressão |
| | (4) Pairplot de 5 variáveis de processo — identificar à primeira vista a variável mais promissora |
| | (5) Heatmap de correlação com anotações |
| **Sequencial** | **Roteiro de EDA em 6 passos** no quadro: |
| | 1. **Visão geral:** `df.info()`, `df.describe()`, `df.shape` — entender o dataset |
| | 2. **Univariada:** Histograma (`sns.histplot`) + Boxplot (`sns.boxplot`) para cada variável |
| | 3. **Série temporal:** `df[col].plot()` — cada variável ao longo do tempo (detectar tendências, drifts, sazonalidade) |
| | 4. **Bivariada:** Scatter + regressão (`sns.regplot`) — pares candidatos |
| | 5. **Multivariada:** Pairplot (`sns.pairplot`) — varredura geral |
| | 6. **Heatmap:** Matriz de correlação (`sns.heatmap(df.corr(), annot=True)`) — resumo numérico |

**Roteiro do professor:**

1. Analogia dos instrumentos da planta (3 min)
2. Galeria de gráficos — um por um, explicando o que cada um revela (12 min)
3. "O que o $R$ de Pearson não conta" — correlação zero não significa independência (3 min)
4. Roteiro de 6 passos no quadro — a "ordem da EDA" (7 min)

**Slides/Quadro:**

- Slide 1: Galeria dos 5 tipos de gráfico com exemplos reais de processo
- Slide 2: Tabela de interpretação do $R$ de Pearson (0-0.3 fraco, 0.3-0.7 moderado, 0.7-1.0 forte) + caveat da não-linearidade
- Slide 3: Gráfico Anscombe — 4 datasets com mesmo $R$ e padrões completamente diferentes
- Quadro: Roteiro EDA em 6 passos numerados

**Fórmula chave:**

$$
R_{xy} = \frac{\sum_{i=1}^n (x_i - \bar{x})(y_i - \bar{y})}{\sqrt{\sum_{i=1}^n (x_i - \bar{x})^2 \sum_{i=1}^n (y_i - \bar{y})^2}}
$$

---

### 3. Prática (40 min) — EDA Completa de uma Planta de Destilação

Dividir em **2 sub-blocos**:

#### 3.1. Exercício Guiado (20 min) — Bloom: Aplicar — Executando o Roteiro de EDA

| Aspecto | Atividade |
|---|---|
| **Bloom: Aplicar** | Executar o roteiro de 6 passos em um dataset de uma planta de destilação com 8 variáveis de processo, gerando todos os gráficos do arsenal da EDA |
| **Ativo** | Duplas seguem o roteiro no Colab, gerando cada gráfico e anotando observações |
| **Reflexivo (2 min)** | Pausa: "Olhe o pairplot. Qual par de variáveis **você não esperava** que fosse correlacionado?" |
| **Sequencial** | Roteiro de 6 passos células numeradas — o notebook já guia a ordem |
| **Sensorial** | **Dataset real**: planta de destilação com 8 variáveis (T_top, T_base, P_coluna, F_alimentação, D_destilado, B_resíduo, R_razão_de_refluxo, composição_destilado) — 30 dias de operação a cada 1 minuto (~43.000 pontos) |

**Enunciado:**

> Você recebeu os dados de **30 dias de operação de uma coluna de destilação de etanol-água**. São 8 variáveis operacionais com milhares de pontos cada. Sua missão: executar o roteiro completo de EDA para entender o comportamento da coluna.
>
> 1. **Visão geral:** `df.info()`, `df.describe()`, verificar range de cada variável
> 2. **Histogramas:** `sns.histplot(df, bins=50)` — quais variáveis são normais? bimodais?
> 3. **Boxplots:** `sns.boxplot(data=df)` — identificar outliers em escala comparável (use `orient='h'`)
> 4. **Séries temporais:** `df[['T_top', 'T_base', 'P_coluna']].plot(subplots=True)` — 3 dias de amostra
> 5. **Pairplot:** `sns.pairplot(df, vars=['T_top', 'T_base', 'P_coluna', 'composicao'], corner=True)` — visão das relações
> 6. **Heatmap:** `sns.heatmap(df.corr(), annot=True, cmap='RdBu', center=0)` — mapa de correlações
>
> Para **cada gráfico**, escreva 1 frase de observação técnica no notebook (em markdown).

**Resolução esperada:**

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Visão geral
df = pd.read_csv('coluna_destilacao_30dias.csv', parse_dates=['timestamp'])
df.set_index('timestamp', inplace=True)
print(df.info())
print(df.describe())

# 2. Histogramas (selecionar 4 variáveis principais)
fig, axes = plt.subplots(2, 2, figsize=(12, 8))
cols = ['T_top', 'T_base', 'P_coluna', 'composicao']
for ax, col in zip(axes.ravel(), cols):
    sns.histplot(df[col], bins=50, kde=True, ax=ax)
    ax.set_title(f'Distribuição de {col}')
plt.tight_layout()

# 3. Boxplot conjunto
plt.figure(figsize=(10, 6))
sns.boxplot(data=df[cols], orient='h')
plt.title('Boxplot das variáveis principais')

# 4. Séries temporais (amostra de 3 dias)
df_3d = df['2024-06-01':'2024-06-03']
df_3d[['T_top', 'T_base']].plot(figsize=(14, 5), title='Temperaturas topo e base — 3 dias')

# 5. Pairplot
sns.pairplot(df, vars=cols, corner=True, kind='reg',
             plot_kws={'line_kws': {'color': 'red', 'alpha': 0.3}})

# 6. Heatmap de correlação
plt.figure(figsize=(10, 8))
sns.heatmap(df.corr(), annot=True, fmt='.2f', cmap='RdBu', center=0,
            square=True, linewidths=0.5)
plt.title('Matriz de Correlação — Coluna de Destilação')
```

**Gabarito esperado (observações):**

- **T_top:** distribuição aproximadamente normal centrada em ~78 °C (azeótropo)
- **T_base:** ~98-100 °C, com leve assimetria positiva (água pura na base)
- **P_coluna:** distribuição bimodal! (dois regimes: operação normal e start-up)
- **composição:** distribuição com cauda esquerda — eventual perda de pureza
- **Correlação forte esperada:** T_top vs composição ($R \approx -0.85$) — quanto maior a temperatura de topo, menor o teor de etanol
- **Correlação moderada:** T_base vs P_coluna ($R \approx 0.6$)
- **Não-correlação esperada:** F_alimentação vs composição ($R \approx -0.1$) — a composição é controlada pela razão de refluxo, não pela vazão

#### 3.2. Exercício em Grupo (20 min) — Bloom: Analisar e Avaliar — Diagnóstico Visual da Planta

| Aspecto | Atividade |
|---|---|
| **Bloom: Analisar** | Cada grupo recebe **um período diferente** de operação (operação normal, start-up, perturbação) — precisa comparar os padrões visuais entre períodos |
| **Bloom: Avaliar** | "Qual período é **mais adequado** para treinar um modelo de soft-sensor? Por que os dados do start-up podem enviesar o modelo?" |
| **Ativo** | Grupos apresentam o heatmap do seu período — a sala vê heatmaps de 4 períodos diferentes lado a lado |
| **NT** | **Problema aberto**: "O pairplot mostra uma relação **não-linear** entre P_coluna e T_base. Que transformação você aplicaria nos dados para linearizar essa relação antes de modelar?" (log? quadrática?) |
| **SJ** | **Checklist de EDA**: Meu relatório de EDA: [ ] distribuições analisadas, [ ] boxplots gerados, [ ] séries temporais plotadas, [ ] pairplot gerado, [ ] heatmap interpretado, [ ] correlações identificadas, [ ] texto markdown com observações |

**Enunciado:**

> Cada grupo recebe um **subset temporal** diferente do dataset de 30 dias:
>
> - **Grupo A:** Semana 1 — operação normal, estado estacionário
> - **Grupo B:** Semana 2 — start-up após parada programada
> - **Grupo C:** Semana 3 — perturbação externa (mudança de especificação do produto)
> - **Grupo D:** Semana 4 — operação com incrustação incipiente (drift lento)
>
> Para cada grupo:
> 1. Gere o heatmap de correlação do seu período
> 2. Compare com o heatmap geral (de 30 dias) — o que mudou nas correlações?
> 3. Responda: "Este período é representativo para treinar um modelo de predição de composição? Por quê?"
> 4. **Bônus NT:** Se você tivesse que descartar um dos 4 períodos para não enviesar o modelo, qual seria?

---

### 4. Discussão (15 min)

| Tempo | Atividade |
|---|---|
| 5 min | **Ativo:** Grupos mostram os heatmaps dos 4 períodos — a sala vê a matriz variar entre semanas |
| 5 min | **Bloom: Avaliar:** Professor media o debate: "O heatmap do start-up é radicalmente diferente — as correlações 'normais' desaparecem. Incluir ou excluir? Qual o impacto na generalização do modelo?" Conclusão: a EDA revela que o modelo precisa ser treinado em dados representativos |
| 5 min | **Reflexivo:** "Escreva **1 descoberta** que a EDA revelou sobre o processo que você jamais saberia olhando só números" |

### 5. Fechamento e Tarefa (10 min)

| Tempo | Atividade |
|---|---|
| 3 min | **Síntese:** o professor retoma em 3 pontos no quadro — o que a aula provou · o que ela **não** prova · o que fica em aberto — fechando o objetivo declarado: *"Capacitar o aluno a explorar visualmente bases de dados industriais usando Seaborn e Matplotlib — identificando distribuições, correlações, anomalias visuais e..."* |
| 3 min | **Disparo da Tarefa Pós-Aula:** leitura do enunciado e da rubrica, prazo explícito (**Antes da Aula 6 (7 dias)**) e dúvidas de interpretação resolvidas em sala, não por e-mail |
| 2 min | **Preview da Aula 5:** "Na próxima aula, vamos construir nosso primeiro modelo preditivo — Regressão Linear, Árvores de Decisão. Agora que conhecemos as features e as correlações, estamos prontos para modelar." |
| 2 min | **Ticket de saída:** cada aluno entrega, em 1 frase, sua resposta à pergunta-desafio da aula — porta de saída que o professor lê antes da próxima aula |

---

### 6. Tarefa Pós-Aula (Bloom: Criar)

**Enunciado:**

> **Tarefa individual — "Relatório de EDA de um Processo"**
>
> Escolha **um dataset industrial** (pode ser o mesmo da aula, o da tarefa anterior, ou um novo — Kaggle/UCI):
>
> Crie um notebook Colab com um relatório visual completo contendo:
>
> 1. **Capas:** Título, autor, fonte dos dados, período
> 2. **Seção 1 — Visão Geral:** `info()`, `describe()`, primeiras linhas
> 3. **Seção 2 — Distribuições:** histogramas + KDE para 5 variáveis, com comentários (quais são normais? quais são bimodais?)
> 4. **Seção 3 — Séries Temporais:** gráfico de 3 variáveis ao longo do tempo — identificar tendências e anomalias visuais
> 5. **Seção 4 — Correlações:** pairplot (corner) + heatmap com anotações; destaque os 3 pares mais correlacionados e explique **fisicamente** cada um
> 6. **Seção 5 — Conclusão:** em 3 parágrafos: (a) o processo parece bem operado? (b) que variável você usaria como target de um modelo? (c) que variáveis seriam features?
>
> **Trilha NT (desafio extra, opcional):** Adicione uma seção de **análise de séries temporais** — decomponha uma variável em tendência + sazonalidade + resíduo usando `seasonal_decompose` (statsmodels), e identifique ciclos diários ou semanais na operação.
>
> **Trilha SJ (checklist obrigatório):** [ ] 5 seções numeradas, [ ] pelo menos 6 gráficos, [ ] heatmap com valores, [ ] texto markdown em todas as seções, [ ] 3 correlações explicadas fisicamente, [ ] conclusão em 3 parágrafos.

**Entrega:** Link do Google Colab compartilhado (permissão de leitura).  
**Prazo:** Antes da Aula 6 (7 dias).

**Critérios de avaliação:**

| Critério | Peso |
|---|---|
| 5 seções completas com gráficos pertinentes | 25 % |
| Heatmap + pairplot gerados e interpretados | 20 % |
| Explicação física de 3 correlações | 25 % |
| Conclusão coerente (modelo viável? quais features?) | 20 % |
| Qualidade estética dos gráficos (títulos, legendas) | 10 % |
| Bônus NT: decomposição sazonal com `seasonal_decompose` | +20 % |

---

## Materiais Necessários

- [ ] Slides (PowerPoint/PDF) — galeria de gráficos, interpretação de $R$, roteiro EDA
- [ ] Notebook template com roteiro EDA de 6 passos
- [ ] Dataset CSV: `coluna_destilacao_30dias.csv` (8 variáveis, 43.000 pontos)
- [ ] Subsets do dataset por período (start-up, normal, perturbação, drift)
- [ ] Acesso ao Google Colab
- [ ] Quadro branco + pilotos coloridos
- [ ] Projetor

## Bibliografia / Referências

- Referências
- MCKINNEY, W. Python para Análise de Dados. Novatec, 2018 — Cap 9 (Plotting), Cap 10 (Time Series)
- GÉRON, A. Mãos à Obra. Alta Books, 2021 — Cap 2 (EDA prática com pandas + matplotlib)
- Documentação: Seaborn — User Guide
- Tutorial: Matplotlib — Pyplot


---

## Checklist de Verificação Pós-Geração

- [x] Duração total = 100 min (10+25+40+15+10)
- [x] 5 blocos: Abertura → Teoria → Prática → Discussão → Fechamento
- [x] Bloom: Lembrar (gráficos que já viram) → Compreender (tipo de gráfico e seu propósito) → Aplicar (roteiro EDA 6 passos) → Analisar (comparar 4 períodos de operação) → Avaliar (qual período usar para treinar modelo?)
- [x] Felder-Silverman: Ativo (geração de gráficos em duplas + discussão comparativa) / Reflexivo (pausa: "qual gráfico revelou algo inesperado?") / Sensorial (dados reais de 30 dias de destilação) / Intuitivo ($R$ de Pearson, distribuições, transformações não-lineares) / Visual (EDA é essencialmente VISUAL — todo o exercício é sobre interpretação de gráficos) / Verbal (anotações markdown em cada gráfico) / Sequencial (roteiro de 6 passos) / Global (EDA como raio-X antes da modelagem)
- [x] MBTI: NT (transformação não-linear de variáveis + decomposição sazonal como bônus) / SJ (cronograma + checklist do relatório de EDA + prazos)
- [x] Dados numéricos realistas com unidades de Engenharia Química (T °C, P bar, vazão L/min, composição %mol)
- [x] Gabarito do exercício principal (correlações esperadas identificadas)
- [x] Roteiro do professor com passo-a-passo para cada bloco
- [x] Tarefa pós-aula com prazo e critérios de avaliação (incluindo trilha NT/SJ)
