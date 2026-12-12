# Plano de Aula: Otimização de Processos com IA — 100 min

**Disciplina:** Inteligência Artificial Aplicada à Engenharia Química  
**Tema:** Integração de modelos de regressão/metamodelos com otimizadores (scipy.optimize) para busca de pontos ótimos de operação  
**Objetivo Geral:** Capacitar o aluno a usar modelos de ML como metamodelos (surrogate models) de processos químicos e acoplá-los a otimizadores numéricos para encontrar condições operacionais ótimas — maximizando rendimento, minimizando custo ou atendendo restrições.

---

## Matriz Pedagógica

| Pilar | Abordagens nesta aula |
|---|---|
| **Bloom** | Lembrar → Compreender → Aplicar → Analisar → Avaliar → **Criar** |
| **Felder-Silverman** | Ativo (implementar otimização com metamodelo em duplas) / Reflexivo (pausa: "otimizar um modelo imperfeito leva a um ponto ótimo real?"); Sensorial (superfície de resposta 3D gerada por ML) / Intuitivo (gradiente descendente, restrições, multiobjetivo); Visual (superfície 3D, curvas de nível, trajetória do otimizador) / Verbal (explicação de cada termo da função objetivo); Sequencial (treinar ML → criar função objetivo → otimizar → validar) / Global (modelo de ML + otimizador = "piloto automático" da planta) |
| **MBTI** | NT (otimização multiobjetivo: maximizar rendimento vs minimizar custo — qual a fronteira de Pareto?) + SJ (checklist: função objetivo, restrições, limites operacionais, validação do ótimo encontrado) |

---

## Desenvolvimento (100 min)

### 1. Abertura (10 min) — Encontrando a Agulha no Palheiro Operacional

| Aspecto | Atividade |
|---|---|
| **Bloom: Lembrar** | "Até agora construímos modelos que **predizem** variáveis de processo. **O que fazer com a predição depois de pronta?**" — eliciar: otimizar, controlar, decidir |
| **Sensorial** | Exibir **superfície 3D** de rendimento de um reator vs T e P — com um ponto ótimo visível. Pergunta: "Como encontrar esse ponto sem testar 10.000 combinações na planta real?" |
| **Global** | **Mapa conceitual**: Modelo de ML (aproxima o processo) → **Metamodelo** → Função objetivo → Otimizador → **Ponto ótimo** → Validar na planta |
| **SJ** | **Cronograma** projetado: 0-10 min → Abertura; 10-35 min → Teoria; 35-75 min → Prática; 75-90 min → Discussão; 90-100 min → Fechamento + tarefa |
| **NT** | **Pergunta desafio**: *"Otimizar o modelo vs otimizar a planta são problemas diferentes. Se o modelo erra em 2%, o ótimo encontrado é confiável?"* |

**Roteiro do professor:**

1. Recall dos modelos preditivos — "para que servem depois de prontos?" (2 min)
2. Superfície 3D com ponto ótimo — motivação (3 min)
3. Mapa conceitual: metamodelo → otimizador → ótimo (2 min)
4. Cronograma + pergunta desafio (3 min)

---

### 2. Teoria (25 min) — Metamodelos e Otimização

| Aspecto | Atividade |
|---|---|
| **Bloom: Compreender** | Analogia: *"O metamodelo é como um simulador de voo — não é o avião real, mas é barato e seguro para testar manobras. O otimizador é o piloto automático que encontra a melhor rota. Juntos, encontram o ponto ótimo sem arriscar a planta."* |
| **Intuitivo** | Dedução dos conceitos: |
| | **Metamodelo (Surrogate Model):** Modelo de ML (RF, XGBoost, MLP) treinado para aproximar a resposta do processo. Usado no lugar da planta real para avaliação rápida. |
| | **Função Objetivo:** $f_{obj}(T, P) = -\text{Rendimento}(T, P)$ (negativo porque minimizamos). Pode incluir penalidades por violação de restrições. |
| | **Restrições:** $T_{min} \leq T \leq T_{max}$, $P_{min} \leq P \leq P_{max}$, $ \Delta T_{max} \leq 5 °C/\text{min}$ |
| | **Otimizadores:** `scipy.optimize.minimize` (métodos baseados em gradiente) vs `differential_evolution` (global, sem gradiente). Para superfícies não-convexas (comuns em processos), o evolucionário é mais seguro. |
| | **Otimização Multiobjetivo:** Maximizar rendimento E minimizar custo — fronteira de Pareto. |
| **Verbal** | Explicação textual: "O perigo do metamodelo é **otimizar onde ele nunca viu dados** — o otimizador pode encontrar um 'ótimo' que é na verdade uma região onde o modelo alucina. Por isso, o ótimo encontrado deve ser **validado**: simular no modelo e, se possível, testar na planta." |
| **Visual** | **Três gráficos nos slides:** (1) Superfície 3D do metamodelo com ponto ótimo marcado; (2) Curvas de nível com trajetória do otimizador; (3) Fronteira de Pareto para dois objetivos conflitantes |
| **Sequencial** | **Pipeline no quadro:** (1) Treinar metamodelo; (2) Definir função objetivo; (3) Definir restrições; (4) Otimizar; (5) Validar ótimo |

**Fórmulas chave:**

$$
\min_{T, P} \; -\hat{y}(T, P) \quad \text{s.a.} \quad T_{\min} \leq T \leq T_{\max}, \; P_{\min} \leq P \leq P_{\max}
$$

---

### 3. Prática (40 min)

#### 3.1. Exercício Guiado (20 min) — Bloom: Aplicar — Metamodelo + Otimizador

| Aspecto | Atividade |
|---|---|
| **Bloom: Aplicar** | Treinar Random Forest como metamodelo do rendimento de um CSTR. Usar `scipy.optimize.differential_evolution` para encontrar T e P ótimos |
| **Ativo** | Duplas implementam: treinar ML → criar função objetivo → otimizar → plotar |
| **Reflexivo (2 min)** | Pausa: "O `differential_evolution` achou o mesmo ponto que o `minimize`? E se a superfície tiver vários máximos locais?" |
| **Sequencial** | Pipeline de 5 passos com células numeradas |
| **Sensorial** | Dataset CSTR com T (70–130 °C), P (5–12 bar), rendimento como target |

**Enunciado:**

> Usando o dataset `cstr_rendimento.csv`, treine um Random Forest como metamodelo e encontre a temperatura e pressão que maximizam o rendimento:
>
> 1. Treine `RandomForestRegressor(n_estimators=200)` para predizer rendimento a partir de `[T, P]`
> 2. Defina função objetivo: `fun = lambda x: -metamodelo.predict([x])[0]`
> 3. Otimize com `differential_evolution(fun, bounds=[(70,130), (5,12)])`
> 4. Plote superfície 3D + ponto ótimo encontrado

**Gabarito numérico:** Ótimo esperado: T ≈ 115 °C, P ≈ 8 bar, rendimento ≈ 92%.

#### 3.2. Exercício em Grupo (20 min) — Bloom: Analisar — Comparação de Métodos

| Aspecto | Atividade |
|---|---|
| **Bloom: Analisar** | Cada grupo testa um otimizador diferente e compara convergência |
| **Ativo** | Grupos testam `Nelder-Mead`, `BFGS`, `differential_evolution`, `SHGO` |
| **NT** | "Por que o BFGS para em ótimo local e o `differential_evolution` encontra o global? Em que situação o BFGS seria preferível mesmo com risco de ótimo local?" |
| **SJ** | **Checklist:** [ ] metamodelo treinado, [ ] função objetivo, [ ] restrições, [ ] otimização executada, [ ] ótimo validado, [ ] gráfico gerado |

---

### 4. Discussão (15 min)

| Tempo | Atividade |
|---|---|
| 5 min | **Ativo:** Grupos mostram o ponto ótimo encontrado por cada método |
| 5 min | **Bloom: Avaliar:** "O ótimo encontrado pelo metamodelo é confiável? Se o modelo erra 2% no rendimento, o ótimo real pode estar em T diferente. Como mitigar?" (resposta: validar com simulação, buscar região plana) |
| 5 min | **Reflexivo:** "Escreva **1 cuidado** essencial ao otimizar usando um metamodelo" |

### 5. Fechamento e Tarefa (10 min)

| Tempo | Atividade |
|---|---|
| 3 min | **Síntese:** o professor retoma em 3 pontos no quadro — o que a aula provou · o que ela **não** prova · o que fica em aberto — fechando o objetivo declarado: *"Capacitar o aluno a usar modelos de ML como metamodelos (surrogate models) de processos químicos e acoplá-los a otimizadores numéricos para encontrar condições..."* |
| 3 min | **Disparo da Tarefa Pós-Aula:** leitura do enunciado e da rubrica, prazo explícito (**Antes da Aula 17 (7 dias)**) e dúvidas de interpretação resolvidas em sala, não por e-mail |
| 2 min | **Preview da Aula 16:** "Na próxima aula, vamos usar esses modelos dentro de uma malha de controle — o Controle Preditivo (MPC)."
| 2 min | **Ticket de saída:** cada aluno entrega, em 1 frase, sua resposta à pergunta-desafio da aula — porta de saída que o professor lê antes da próxima aula |

---

### 6. Tarefa Pós-Aula (Bloom: Criar)

**Enunciado:**

> Usando o dataset `coluna_destilacao_30dias.csv`, treine um metamodelo XGBoost para predizer composição do destilado a partir de `[R_refluxo, T_top, P_coluna]`. Otimize a razão de refluxo para maximizar pureza com restrição de custo energético (R_refluxo < 8).
>
> **Trilha NT:** Implemente otimização multiobjetivo: maximizar pureza E minimizar R_refluxo (custo). Plote a fronteira de Pareto.
>
> **Trilha SJ:** Checklist: [ ] metamodelo, [ ] função objetivo, [ ] otimização, [ ] validação, [ ] conclusão.

**Entrega:** Link do Google Colab. Prazo: Antes da Aula 17 (7 dias).

**Critérios de avaliação:**

| Critério | Peso |
|---|---|
| Metamodelo XGBoost treinado e validado | 25 % |
| Função objetivo bem definida (pureza + custo) | 20 % |
| Otimização com restrição (R_refluxo < 8) | 25 % |
| Validação do ótimo encontrado | 15 % |
| Conclusão com recomendação fundamentada | 15 % |
| Bônus NT: desafio extra implementado | +20 % |

---

## Materiais Necessários
- [ ] Slides — superfície 3D, métodos de otimização, fronteira de Pareto
- [ ] Notebook template — metamodelo + otimizador
- [ ] Dataset: `cstr_rendimento.csv`

## Bibliografia
- Referências
- GÉRON, A. Mãos à Obra. Alta Books, 2021 — Cap 2
- Documentação: Scipy.Optimize


---

## Checklist de Verificação
- [x] Duração total = 100 min
- [x] 5 blocos: Abertura → Teoria → Prática → Discussão → Fechamento
- [x] Bloom: Lembrar → Compreender → Aplicar → Analisar → Avaliar
- [x] Felder-Silverman: 4 dimensões representadas
- [x] MBTI: NT (multiobjetivo) + SJ (checklist)
- [x] Gabarito numérico fornecido
- [x] Roteiro do professor
- [x] Tarefa pós-aula com trilhas NT/SJ
