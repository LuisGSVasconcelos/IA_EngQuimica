# Plano de Aula: Introdução à IA na Engenharia Química — 100 min

**Disciplina:** Inteligência Artificial Aplicada à Engenharia Química  
**Tema:** O papel do engenheiro de processos na era dos dados — Indústria 4.0, PIMS/SCADA e primeiros passos em Python  
**Objetivo Geral:** Capacitar o aluno a situar a IA no contexto da Engenharia Química, reconhecer a arquitetura de dados industriais (PIMS/SCADA) e executar seu primeiro notebook Python para análise de dados de processo.

---

## Matriz Pedagógica

| Pilar | Abordagens nesta aula |
|---|---|
| **Bloom** | Lembrar → Compreender → Aplicar → Analisar |
| **Felder-Silverman** | Ativo (discussão em trios) / Reflexivo (escrita individual); Sensorial (dados reais de planta) / Intuitivo (conceito de IA); Visual (diagrama PIMS/SCADA) / Verbal (explicação do fluxo); Sequencial (setup passo-a-passo do Colab) / Global (mapa da Indústria 4.0) |
| **MBTI** | NT (desafio: "o que mais poderia ser otimizado com IA em uma planta?") + SJ (checklist de setup do ambiente + prazos de entrega do lab) |

---

## Desenvolvimento (100 min)

### 1. Abertura (10 min) — O Engenheiro Químico na Era dos Dados

| Aspecto | Atividade |
|---|---|
| **Bloom: Lembrar** | "O que é uma variável de processo? Dê 3 exemplos" — recall da instrumentação vista em Fenômenos de Transporte ou Controle |
| **Sensorial** | Exibir um **gráfico real de 24h de uma planta química** (temperatura do reator, vazão de alimentação, pressão da coluna) — dados brutos com ruído. Pergunta: "O que esses dados dizem?" |
| **Global** | **Mapa conceitual da Indústria 4.0** — da camada física (sensores/atuadores) até a camada de decisão (IA, otimização). Mostrar onde o engenheiro químico atua. |
| **SJ** | **Objetivo explícito + cronograma** da aula projetado: 0-10 min → Contexto; 10-35 min → Conceitos; 35-75 min → Mão na massa; 75-90 min → Discussão; 90-100 min → Tarefa. |
| **NT** | **Pergunta desafio**: *"Se você pudesse perguntar qualquer coisa sobre os 10 mil sensores de uma planta de eteno, o que perguntaria?"* (ativa o pensamento estratégico) |

**Roteiro do professor:**

1. Boas-vindas e apresentação do curso (2 min)
2. Projetar gráfico real de 24h de um CSTR industrial — mostrar como os dados "conversam" (2 min)
3. Perguntar "O que esses números significam?" — ativar recall (2 min)
4. Apresentar o mapa da Indústria 4.0 (1 min)
5. Explicar o cronograma da aula (1 min)
6. Lançar a pergunta desafio NT — deixar no ar (2 min)

---

### 2. Teoria (25 min) — Indústria 4.0, PIMS/SCADA e o Papel dos Dados na Engenharia Química

| Aspecto | Atividade |
|---|---|
| **Bloom: Compreender** | Analogia: *"SCADA é como o sistema nervoso da planta — sensores são as terminações nervosas que enviam sinais elétricos para a medula (controladores), que por sua vez vão para o cérebro (PIMS), onde a informação é armazenada, interpretada e usada para decisões."* |
| **Intuitivo** | Dedução do conceito de *modelo baseado em dados*: $y = f(\text{dados de entrada})$ — sem equações de balanço, apenas padrões aprendidos. Contrastar com o modelo fenomenológico que eles conhecem (balanços de massa e energia). |
| **Verbal** | Explicação textual: "O PIMS (Plant Information Management System) coleta e armazena séries temporais de milhares de variáveis. O engenheiro do futuro usa esses dados não só para relatórios, mas para construir modelos preditivos — soft-sensors, detecção de anomalias, otimização em tempo real." |
| **Visual** | **Diagrama de blocos (PFD conceitual)** mostrando o fluxo: Sensores → RTU/PLC → SCADA → PIMS → Dashboard + Modelos de IA. Cada bloco com cor diferente. |
| **Sequencial** | Passo-a-passo da **jornada do dado industrial**: (1) medição → (2) conversão 4-20 mA → (3) registro no PLC → (4) envio ao SCADA → (5) armazenamento no PIMS → (6) exportação em CSV → (7) análise em Python. |

**Roteiro do professor:**

1. Analogia SCADA/PIMS como sistema nervoso (5 min)
2. Contraste modelo fenomenológico vs. modelo baseado em dados (5 min)
3. Diagrama de blocos da arquitetura (5 min)
4. Jornada do dado — passo-a-passo no quadro (5 min)
5. Transição: "Agora vamos ver esses dados na prática com Python" (5 min) — explicar o que é um notebook Jupyter/Colab

**Slides/Quadro:**

- Slide 1: Diagrama da arquitetura PIMS/SCADA com blocos coloridos
- Slide 2: Comparação: equações de balanço vs. $y = f(\text{dados})$
- Slide 3: Print screen de um PIMS real (Aspen InfoPlus.21 ou OSIsoft PI)
- Quadro: Passo-a-passo da jornada do dado

---

### 3. Prática (40 min) — Seu Primeiro Notebook: Dados de Processo no Python

Dividir em **2 sub-blocos**:

#### 3.1. Exercício Guiado (20 min) — Bloom: Aplicar — Setup do Google Colab + Pandas básico

| Aspecto | Atividade |
|---|---|
| **Bloom: Aplicar** | Abrir o Google Colab, importar pandas, carregar um CSV real de dados de planta (temperatura, pressão, vazão), exibir as primeiras 5 linhas, calcular estatísticas descritivas |
| **Ativo** | Trios seguem o roteiro projetado: cada trio com um notebook aberto e compartilhando descobertas |
| **Reflexivo (2 min)** | Pausa: "Anote **uma** coisa nova que você aprendeu sobre os dados" |
| **Sequencial** | Algoritmo passo-a-passo no quadro/mentoria: `import pandas as pd` → `df = pd.read_csv()` → `df.head()` → `df.describe()` → `df.info()` |
| **Sensorial** | **Dados reais**: usar dataset público de coluna de destilação (disponibilizar CSV com 5000 linhas de T, P, F, composição) |

**Enunciado:**

> Você é um engenheiro de processos na planta Química ABC. Recebeu um arquivo CSV com dados de 24h de operação de uma coluna de destilação de etanol-água. Sua missão: carregar os dados, verificar quantas variáveis existem, calcular média/desvio padrão de cada uma, e identificar se há valores ausentes.

**Código esperado:**

```python
import pandas as pd
import numpy as np

url = "https://raw.githubusercontent.com/.../coluna_destilacao_24h.csv"
df = pd.read_csv(url)

df.head()          # Primeiras 5 linhas
df.info()          # Tipos e null counts
df.describe()      # Estatísticas descritivas
```

**Gabarito numérico:**

- Dataset deve ter ~6 colunas (T_top, T_base, P_coluna, F_alimentação, D_destilado, B_resíduo)
- ~1000-5000 linhas (amostragem a cada 30-60s)
- Valores ausentes: nenhum ou < 0.5%
- Média de T_top: ~78 °C (etanol), T_base: ~100 °C (água)

#### 3.2. Exercício em Grupo (20 min) — Bloom: Analisar — Interpretando os Dados da Planta

| Aspecto | Atividade |
|---|---|
| **Bloom: Analisar** | Os grupos comparam resultados entre si e respondem: "O que a média de T_top ≈ 78 °C nos diz sobre a composição do topo? Há alguma correlação clara entre T_base e P_coluna?" |
| **Ativo** | Grupos de 3-4 comparam os dataframes que carregaram e discutem as correlações |
| **NT** | **Problema aberto**: "Se você quisesse estimar a composição do destilado a partir de T_top e P_coluna, que modelo simples você usaria? Quantos dados precisaria?" (sem resolver, apenas conceituar) |
| **SJ** | **Checklist de verificação**: "Seu notebook tem: ( ) `import pandas` ( ) `df.head()` ( ) `df.describe()` ( ) identificou pelo menos 1 correlação? ( ) escreveu 1 observação em português?" |

**Enunciado:**

> Com o dataset carregado, cada grupo deve:
> 1. Calcular a correlação entre T_top e P_coluna usando `df.corr()`
> 2. Gerar um gráfico simples com `df.plot()` mostrando T_top ao longo do tempo
> 3. Escrever 1 parágrafo interpretando: "O que aconteceu na coluna entre 14h e 16h?"

**Gabarito numérico esperado:**

- `T_top` média ≈ 78.0 ± 0.5 °C (azeótropo etanol-água)
- Correlação T_top vs P_coluna: moderada a fraca ($R \approx 0.3$–$0.5$)
- Variação temporal: deve haver oscilações de 0.5–1 °C na temperatura de topo

---

### 4. Discussão (15 min)

| Tempo | Atividade |
|---|---|
| 5 min | **Ativo:** 2 grupos voluntários apresentam (2 min cada) o que descobriram sobre os dados — "qual a maior surpresa?" |
| 5 min | **Bloom: Avaliar:** Professor media: "Qual é **a variável mais importante** para controlar a pureza do destilado? Por que T_top é mais informativa que F_alimentação?" — discussão guiada comparando opiniões |
| 3 min | **Reflexivo:** "Escreva **1 insight** que você teve sobre como dados de planta podem ser usados + **1 dúvida** que ainda tem sobre Python/Pandas" |
| 2 min | **Colheita de dúvidas:** quadro dividido em "resolvido / pendente"; as pendências viram abertura da Aula 2 |

---

### 5. Fechamento e Colheita (10 min)

| Tempo | Atividade |
|---|---|
| 4 min | **Síntese:** professor retoma os 3 pontos-chave (dado bruto ≠ informação; PIMS/SCADA como fonte; Pandas como ferramenta) e amarra com a pergunta desafio NT lançada na abertura |
| 2 min | **Preview da Aula 2:** "Na próxima aula, vamos limpar dados de verdade — com outliers, falhas de sensor e ruído. É aí que a diversão começa." |
| 2 min | **Combinados:** instalar/acessar o Colab até a próxima aula; trazer a tarefa pós-aula impressa ou no notebook |
| 2 min | **Checagem de saída (ticket de saída):** cada aluno entrega em 1 frase "o que é um dado de processo para mim agora" — lido em voz alta por 3 voluntários |

---

### 6. Tarefa Pós-Aula (Bloom: Criar)

**Enunciado:**

> **Tarefa individual — "Meu Primeiro Mini-Relatório"**
>
> Usando qualquer conjunto de dados de processo que você encontrar (sugestão: buscar na internet "chemical process dataset csv" ou usar dados de temperatura do seu dia a dia), crie um notebook no Google Colab que:
>
> 1. Importe pandas e carregue o dataset
> 2. Exiba as primeiras 10 linhas
> 3. Calcule estatísticas descritivas
> 4. Gere **1 gráfico** de uma variável ao longo do tempo
> 5. Escreva **3 bullet points** de observações técnicas (em português)
>
> **Trilha NT (desafio extra, opcional):** Tente encontrar um dataset com **pelo menos 5 variáveis** e calcule a matriz de correlação. Identifique o par de variáveis mais correlacionado e explique **por que** elas se correlacionam fisicamente.
>
> **Trilha SJ (checklist obrigatório):** Notebook comentado → [ ] célula 1: import, [ ] célula 2: load, [ ] célula 3: head, [ ] célula 4: describe, [ ] célula 5: plot, [ ] célula 6: texto markdown com observações.

**Entrega:** Notebook `.ipynb` compartilhado via link do Google Colab.  
**Prazo:** Antes da Aula 3 (7 dias).

**Critérios de avaliação:**

| Critério | Peso |
|---|---|
| Código executa sem erros | 30 % |
| Estatísticas descritivas corretas | 20 % |
| Gráfico gerado com legendas | 20 % |
| Observações técnicas relevantes | 30 % |
| Bônus NT: matriz de correlação + explicação física | +20 % |

---

## Materiais Necessários

- [ ] Slides (PowerPoint/PDF) — arquitetura PIMS/SCADA, mapa Indústria 4.0
- [ ] Notebook template para o exercício guiado (`.ipynb`)
- [ ] Dataset público CSV: coluna de destilação 24h (link para raw)
- [ ] Acesso ao Google Colab (navegador)
- [ ] Quadro branco + pilotos coloridos
- [ ] Projetor

## Bibliografia / Referências

- Referências
- GE, Z.; SONG, Z.; DING, S. X.; HUANG, B. Data Mining and Analytics in the Process Industry: The Role of Machine Learning. IEEE Access, v. 5, p. 20590–20616, 2017. (revisão geral da área)
- DOBBELAERE, M. R.; PLEHIERS, P. P.; VAN DE VIJVER, R.; STEVENS, C. V.; VAN GEEM, K. M. Machine Learning in Chemical Engineering: Strengths, Weaknesses, Opportunities, and Threats. Engineering, v. 7, n. 9, p. 1201–1211, 2021.
- MCKINNEY, W. Python para Análise de Dados. Novatec, 2018 — Cap 1–2
- Tutorial: Pandas 10-min guide


---

## Checklist de Verificação Pós-Geração

- [x] Duração total = 100 min (10+25+40+15+10)
- [x] 5 blocos: Abertura → Teoria → Prática → Discussão → Fechamento
- [x] Bloom: Lembrar → Compreender → Aplicar → Analisar (Avaliar na discussão, Criar na tarefa)
- [x] Felder-Silverman: Ativo (trios) / Reflexivo (2 min de escrita) / Sensorial (dados reais CSV) / Intuitivo (conceito de modelo vs. balanços) / Visual (diagrama PIMS/SCADA) / Verbal (explicação textual) / Sequencial (passo-a-passo do Pandas) / Global (mapa Indústria 4.0)
- [x] MBTI: NT (pergunta desafio inicial + trilha opcional de correlação) / SJ (cronograma + checklist do notebook + prazos)
- [x] Dados numéricos realistas com unidades de Engenharia Química
- [x] Gabarito numérico do exercício principal
- [x] Roteiro do professor com passo-a-passo para cada bloco
- [x] Tarefa pós-aula com prazo e critérios de avaliação (incluindo trilha NT/SJ)
