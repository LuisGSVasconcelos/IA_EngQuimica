# Plano de Aula: Estrutura e Tratamento de Dados Industriais — 100 min

**Disciplina:** Inteligência Artificial Aplicada à Engenharia Química  
**Tema:** Leitura de séries temporais com Pandas — limpeza de dados: remoção de outliers, tratamento de ruídos e falhas de leitura  
**Objetivo Geral:** Capacitar o aluno a carregar séries temporais industriais reais, identificar e tratar dados faltantes, outliers e ruídos de medição usando Pandas e métodos estatísticos.

---

## Matriz Pedagógica

| Pilar | Abordagens nesta aula |
|---|---|
| **Bloom** | Lembrar → Compreender → Aplicar → Analisar |
| **Felder-Silverman** | Ativo (limpeza em duplas) / Reflexivo (pausa para anotar critérios de rejeição); Sensorial (CSV real com falhas) / Intuitivo (fundamento estatístico: Z-score, IQR); Visual (plots de séries "sujas" vs "limpas") / Verbal (explicação de cada técnica); Sequencial (pipelines passo-a-passo de limpeza) / Global (mapa conceitual: dado bruto → tratado → modelo confiável) |
| **MBTI** | NT (qual o melhor critério de outliers para cada variável? problema aberto) + SJ (checklist de verificação de qualidade dos dados) |

---

## Desenvolvimento (100 min)

### 1. Abertura (10 min) — Dados Reais São Imperfeitos

| Aspecto | Atividade |
|---|---|
| **Bloom: Lembrar** | "Na aula passada, carregamos um CSV e calculamos estatísticas. **O que pode estar errado** com dados de planta?" — eliciar: sensor quebrado, ruído, outlier, dado faltante |
| **Sensorial** | Exibir **dois gráficos lado a lado** do mesmo período da mesma planta: (A) dados crus como saíram do PIMS, com picos, lacunas e ruído; (B) mesmos dados após limpeza profissional. Pergunta: "Qual você confiaria para treinar um modelo?" |
| **Global** | **Mapa conceitual** do fluxo completo: Dado Bruto (PIMS) → Filtragem → Tratamento de Missing → Remoção de Outliers → Dado Limpo → Modelo. Hoje estamos nos degraus 2, 3 e 4. |
| **SJ** | **Cronograma da aula** projetado: 0-10 min → Abertura; 10-35 min → Teoria das técnicas; 35-75 min → Limpeza prática no Colab; 75-90 min → Discussão comparativa; 90-100 min → Fechamento + tarefa. |
| **NT** | **Pergunta desafio**: *"Se 30% dos dados de um sensor estão corrompidos, você descarta o sensor inteiro ou tenta recuperar? Qual o limite aceitável?"* |

**Roteiro do professor:**

1. Recall rápido — "Quem conseguiu fazer o gráfico da tarefa?" (2 min)
2. Mostrar os dois gráficos A e B — Choque visual (2 min)
3. Pergunta: "O que pode ter causado cada anomalia?" — tempestade elétrica? incrustação? manutenção? (2 min)
4. Mapa conceitual do fluxo de limpeza (1 min)
5. Cronograma (1 min)
6. Pergunta desafio NT (2 min)

---

### 2. Teoria (25 min) — Técnicas de Limpeza de Dados Industriais

| Aspecto | Atividade |
|---|---|
| **Bloom: Compreender** | Analogia: *"Dados industriais são como amostras de um laboratório — se a amostra está contaminada, a análise não vale nada. A limpeza é a etapa mais importante e a mais subestimada."* |
| **Intuitivo** | Dedução dos critérios estatísticos: |
| | **Dados faltantes (NaN):** `df.isnull().sum()` — por que ocorrem? (sensor offline, manutenção, falha de comunicação) |
| | **Outliers:** Z-score ($|Z| > 3$) vs. IQR ($Q1 - 1.5 \times IQR$ ou $Q3 + 1.5 \times IQR$) — qual usar para cada variável de processo? |
| | **Ruído:** Média móvel (`rolling(window).mean()`) vs. filtro mediano — suavizar sem destruir a dinâmica |
| **Verbal** | Explicação textual: "Um outlier em P_coluna pode ser uma abertura real de válvula de alívio (evento verdadeiro) ou um pico espúrio (sensor com mau contato). A diferença entre descartar um evento real e manter um dado corrompido é o que separa um bom de um mau tratamento." |
| **Visual** | **Gráficos exemplos** no slide: (1) série temporal com lacunas; (2) boxplot identificando outliers; (3) série antes e depois da média móvel. Identificar visualmente cada anomalia antes de aplicar a técnica. |
| **Sequencial** | **Pipeline de limpeza passo-a-passo** no quadro: |
| | 1. `df.info()` → identificar colunas com NaN |
| | 2. `df.isnull().sum()` / `df.isnull().mean()` → quantificar missing |
| | 3. Decidir: `df.dropna()` (se <5%) ou `df.fillna(method='ffill')` (se série temporal) |
| | 4. Identificar outliers: `df['col'].plot.box()` → inspeção visual |
| | 5. Calcular Z-score ou IQR → criar máscara booleana |
| | 6. Remover ou substituir outliers detectados |
| | 7. Suavizar ruído: `df['col'].rolling(5).mean()` |

**Roteiro do professor:**

1. Analogia do laboratório + consequências de dados sujos (4 min)
2. Três problemas: NaN, outliers, ruído — explicar cada um com gráficos reais (8 min)
3. Z-score vs. IQR: quando usar cada um? (4 min)
4. Média móvel para suavização: conceito + janela adequada (4 min)
5. Pipeline completo no quadro — referência visual para a prática (5 min)

**Slides/Quadro:**

- Slide 1: Série temporal com 3 tipos de anomalia apontadas (setas)
- Slide 2: Fórmulas Z-score e IQR com exemplos numéricos
- Slide 3: Gráfico sobreposto: dado cru → média móvel janela 5 → janela 20
- Quadro: Pipeline sequencial de limpeza

**Fórmulas chave:**

$$
Z_i = \frac{x_i - \mu}{\sigma} \quad \text{outlier se } |Z_i| > 3
$$

$$
IQR = Q3 - Q1 \quad \text{limites: } [Q1 - 1.5 \times IQR,\; Q3 + 1.5 \times IQR]
$$

$$
\text{Média Móvel: } \hat{x}_t = \frac{1}{n} \sum_{k=0}^{n-1} x_{t-k}
$$

---

### 3. Prática (40 min) — Mão na Massa: Limpando Dados Reais de Planta

Dividir em **2 sub-blocos**:

#### 3.1. Exercício Guiado (20 min) — Bloom: Aplicar — Pipeline de Limpeza

| Aspecto | Atividade |
|---|---|
| **Bloom: Aplicar** | Executar o pipeline completo de limpeza em um dataset real de planta com anomalias inseridas |
| **Ativo** | Duplas resolvem no Colab seguindo o roteiro |
| **Reflexivo (2 min)** | Pausa: "Qual técnica você **não** usaria para remover outliers de temperatura de reator? Por quê?" |
| **Sequencial** | Pipeline passo-a-passo com células numeradas no notebook template |
| **Sensorial** | **Dataset real contaminado**: CSV de 24h de um trocador de calor (T_entrada, T_saída, vazão) com: 3% NaN espalhados, 2 picos espúrios (sensor), 1 período de ruído excessivo (vibração), 1 outlier real (parada programada) |

**Enunciado:**

> Você recebeu dados de 24h de um **trocador de calor casco e tubo** que alimenta uma coluna de destilação. O engenheiro de turno reportou que o sensor de temperatura na saída apresentou leituras estranhas. Sua missão:
>
> 1. Carregar o CSV (`trocador_calor_24h_sujo.csv`)
> 2. Identificar quantos valores ausentes existem e em quais colunas
> 3. Preencher os NaN usando forward fill (`method='ffill'`)
> 4. Detectar outliers na coluna `T_saida` usando o método IQR
> 5. Remover (ou substituir pela mediana) os outliers detectados
> 6. Aplicar média móvel (janela = 5) para suavizar ruído
> 7. Plotar **antes e depois** — gráfico lado a lado

**Resolução esperada:**

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 1. Carregar
df = pd.read_csv('trocador_calor_24h_sujo.csv', parse_dates=['timestamp'])
df.set_index('timestamp', inplace=True)

# 2. Diagnosticar missing
print(df.isnull().sum())
print(f"% missing: {df.isnull().mean() * 100:.2f}%")

# 3. Forward fill (série temporal)
df.fillna(method='ffill', inplace=True)

# 4. Detectar outliers (IQR) em T_saida
Q1 = df['T_saida'].quantile(0.25)
Q3 = df['T_saida'].quantile(0.75)
IQR = Q3 - Q1
lim_inf = Q1 - 1.5 * IQR
lim_sup = Q3 + 1.5 * IQR
outliers = (df['T_saida'] < lim_inf) | (df['T_saida'] > lim_sup)
print(f"Outliers detectados: {outliers.sum()} ({outliers.mean()*100:.1f}%)")

# 5. Substituir outliers pela mediana
mediana = df['T_saida'].median()
df.loc[outliers, 'T_saida'] = mediana

# 6. Média móvel
df['T_saida_suave'] = df['T_saida'].rolling(window=5).mean()

# 7. Plot antes e depois
fig, axes = plt.subplots(1, 2, figsize=(14, 4))
df_original = pd.read_csv('trocador_calor_24h_sujo.csv', parse_dates=['timestamp'])
axes[0].plot(df_original['timestamp'], df_original['T_saida'], 'r-', alpha=0.7)
axes[0].set_title('Original (sujo)')
axes[1].plot(df.index, df['T_saida_suave'], 'b-')
axes[1].set_title('Após limpeza')
plt.tight_layout()
plt.show()
```

**Gabarito numérico:**

- Dataset: ~1400-1500 linhas (amostragem a cada 60s → 24h)
- Missing: ~3% (40-50 linhas) — concentrados em 2 períodos de ~20 min
- Outliers IQR em T_saída: 5-8 pontos (~0.5%)
- T_saída original: média ≈ 85 °C, com picos até 120 °C e quedas até 50 °C
- T_saída limpa: média ≈ 86 °C, desvio reduzido de ~12 °C para ~3 °C
- A mediana do trocador deve estar em torno de 86 °C (operação normal)

#### 3.2. Exercício em Grupo (20 min) — Bloom: Analisar — Diagnóstico Comparativo

| Aspecto | Atividade |
|---|---|
| **Bloom: Analisar** | Cada grupo recebe um dataset com **um tipo diferente de corrupção** (NaN pesado, outlier extremo, ruído de alta frequência, drift de sensor) e precisa diagnosticar qual técnica usar |
| **Ativo** | Grupos de 3 comparam os resultados e discutem: "se eu usar dropna() em vez de ffill(), o que muda?" |
| **NT** | **Problema aberto**: "O outlier que detectamos — é um evento real (abertura de válvula de alívio) ou um falso positivo? Como você diferenciaria sem perguntar ao operador?" (discutir: usar a derivada da pressão, contexto temporal, regras de engenharia) |
| **SJ** | **Checklist de qualidade**: "Meu pipeline: ( ) diagnose de NaN ( ) decisão de preenchimento documentada ( ) critério de outlier definido ( ) outliers tratados ( ) suavização aplicada ( ) gráfico antes/depois gerado ( ) 3 observações escritas" |

**Enunciado:**

> Cada grupo recebe um scenario diferente. Com base no mesmo dataset base:
>
> - **Grupo A:** Dataset com 15% de NaN em rajadas (sensor falhou 4x)
> - **Grupo B:** Dataset com 1 outlier extremo (T_saída = 250 °C por 1 leitura)
> - **Grupo C:** Dataset com ruído de alta frequência (amplitude ± 5 °C)
> - **Grupo D:** Dataset com drift lento (sensor descalibrou 0.5 °C/h)
>
> Respondam: **1)** Qual técnica de limpeza é mais adequada? **2)** Se você aplicar a técnica errada, qual o impacto num modelo que usa esses dados? **3)** Preparem 1 minuto para apresentar o diagnóstico.

---

### 4. Discussão (15 min)

| Tempo | Atividade |
|---|---|
| 5 min | **Ativo:** Cada grupo apresenta (1 min) o diagnóstico do seu cenário — a sala vê os 4 casos diferentes |
| 5 min | **Bloom: Avaliar:** Professor media: "Qual cenário é o **mais perigoso** para treinar um modelo? O drift lento passa despercebido nas estatísticas mas corrói a predição ao longo do tempo — como detectar?" |
| 5 min | **Reflexivo:** "Escreva **1 critério objetivo** que você usará daqui em diante para decidir entre `dropna()` e `ffill()` em dados de processo" |

### 5. Fechamento e Tarefa (10 min)

| Tempo | Atividade |
|---|---|
| 3 min | **Síntese:** o professor retoma em 3 pontos no quadro — o que a aula provou · o que ela **não** prova · o que fica em aberto — fechando o objetivo declarado: *"Capacitar o aluno a carregar séries temporais industriais reais, identificar e tratar dados faltantes, outliers e ruídos de medição usando Pandas e métodos..."* |
| 3 min | **Disparo da Tarefa Pós-Aula:** leitura do enunciado e da rubrica, prazo explícito (**Antes da Aula 4 (7 dias)**) e dúvidas de interpretação resolvidas em sala, não por e-mail |
| 2 min | **Preview da Aula 3:** "Na próxima aula, vamos criar features — lags, médias móveis, taxas de variação — para alimentar modelos preditivos. É a Engenharia de Features, onde a qualidade dos dados vira inteligência." |
| 2 min | **Ticket de saída:** cada aluno entrega, em 1 frase, sua resposta à pergunta-desafio da aula — porta de saída que o professor lê antes da próxima aula |

---

### 6. Tarefa Pós-Aula (Bloom: Criar)

**Enunciado:**

> **Tarefa individual — "Meu Pipeline de Limpeza"**
>
> Baixe qualquer dataset público de processo (sugestões: [Kaggle Chemical Process](https://www.kaggle.com/datasets), [UCI ML Repository](https://archive.ics.uci.edu/ml/datasets.php), ou use o mesmo dataset da aula) e **intencionalmente corrompa** os dados adicionando:
>
> - 2% de NaN aleatórios
> - 3 outliers em uma variável à sua escolha
> - Ruído gaussiano com $\sigma = 2\%$ do valor médio
>
> Depois, crie um notebook que:
>
> 1. Carregue os dados corrompidos
> 2. Diagnostique os problemas (gráficos + tabelas)
> 3. Aplique o pipeline de limpeza (NaN → outliers → ruído)
> 4. Plote **antes vs. depois** em gráficos lado a lado
> 5. Escreva um parágrafo: "Se eu **não tivesse limpo** os dados, meu modelo de predição seria _____ porque _____"
>
> **Trilha NT (desafio extra, opcional):** Implemente dois métodos diferentes de detecção de outliers (Z-score e IQR) e compare os resultados. Um detecta eventos que o outro perde? Por quê?
>
> **Trilha SJ (checklist obrigatório):** Notebook comentado com células numeradas → [ ] diagnóstico, [ ] decisão de NaN, [ ] critério de outlier, [ ] suavização, [ ] antes/depois, [ ] reflexão final.

**Entrega:** Link do Google Colab compartilhado.  
**Prazo:** Antes da Aula 4 (7 dias).

**Critérios de avaliação:**

| Critério | Peso |
|---|---|
| Diagnóstico correto dos problemas (NaN, outliers, ruído) | 25 % |
| Pipeline completo com justificativas das escolhas | 25 % |
| Gráficos antes/depois com legendas | 25 % |
| Parágrafo de reflexão sobre impacto da limpeza | 25 % |
| Bônus NT: comparação Z-score vs IQR com análise | +20 % |

---

## Materiais Necessários

- [ ] Slides (PowerPoint/PDF) — tipos de anomalia, Z-score, IQR, média móvel
- [ ] Notebook template com pipeline base (`.ipynb`)
- [ ] Dataset CSV: `trocador_calor_24h_sujo.csv` (com anomalias inseridas)
- [ ] Versões alternativas do dataset (NaN pesado / outlier extremo / ruído / drift)
- [ ] Acesso ao Google Colab
- [ ] Quadro branco + pilotos coloridos
- [ ] Projetor

## Bibliografia / Referências

- Referências
- MCKINNEY, W. Python para Análise de Dados. Novatec, 2018 — Cap 5, 7, 9
- GE, Z.; SONG, Z.; DING, S. X.; HUANG, B. Data Mining and Analytics in the Process Industry: The Role of Machine Learning. IEEE Access, v. 5, p. 20590–20616, 2017. (seção de tratamento de dados)
- Tutorial: Pandas — Working with missing data


---

## Checklist de Verificação Pós-Geração

- [x] Duração total = 100 min (10+25+40+15+10)
- [x] 5 blocos: Abertura → Teoria → Prática → Discussão → Fechamento
- [x] Bloom: Lembrar (gráficos) → Compreender (Z-score/IQR) → Aplicar (pipeline) → Analisar (diagnóstico por cenário)
- [x] Felder-Silverman: Ativo (limpeza em duplas + discussão) / Reflexivo (pausa para anotar critérios) / Sensorial (CSV real com defeitos) / Intuitivo (Z-score, IQR, média móvel) / Visual (plots sujo vs limpo) / Verbal (explicação de cada técnica) / Sequencial (pipeline 7 passos) / Global (fluxo bruto → tratado → modelo)
- [x] MBTI: NT (comparar métodos de detecção + cenário "evento real vs falso positivo") / SJ (cronograma + checklist do notebook + prazos)
- [x] Dados numéricos realistas com unidades de Engenharia Química (°C, vazão, pressão)
- [x] Gabarito numérico do exercício principal
- [x] Roteiro do professor com passo-a-passo para cada bloco
- [x] Tarefa pós-aula com prazo e critérios de avaliação (incluindo trilha NT/SJ)
