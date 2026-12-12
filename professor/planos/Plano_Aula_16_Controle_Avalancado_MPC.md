# Plano de Aula: Visão Conceitual de Controle Avançado — 100 min

**Disciplina:** Inteligência Artificial Aplicada à Engenharia Química  
**Tema:** Do PID ao Controle Preditivo (MPC): como modelos de IA apoiam a tomada de decisão em malhas de controle  
**Objetivo Geral:** Capacitar o aluno a compreender a evolução do controle de processos — do PID clássico ao MPC baseado em modelo — e simular uma malha MPC com preditor ML, comparando desempenho em tracking de set-point e rejeição de perturbações.

---

## Matriz Pedagógica

| Pilar | Abordagens nesta aula |
|---|---|
| **Bloom** | Lembrar → Compreender → Aplicar → Analisar |
| **Felder-Silverman** | Ativo (simular PID vs MPC em Python) / Reflexivo (pausa: "por que o MPC com modelo imperfeito ainda funciona?"); Sensorial (resposta de malha real com e sem controle) / Intuitivo (horizonte de predição, função custo, restrições); Visual (diagrama de blocos PID vs MPC, gráfico de set-point tracking) / Verbal (explicação do MPC como otimização em tempo real); Sequencial (PID → MPC conceitual → ML+MPC) / Global (controle como objetivo final de toda modelagem de processos) |
| **MBTI** | NT (MPC com modelo não-linear vs linear + horizonte de predição ótimo) + SJ (checklist: malha fechada, horizonte $N$, restrições, frequência de amostragem) |

---

## Desenvolvimento (100 min)

### 1. Abertura (10 min) — Do Retrovisor ao Para-brisa

| Aspecto | Atividade |
|---|---|
| **Bloom: Lembrar** | "Na Aula 15, otimizamos um ponto de operação. **E se as condições mudarem?**" — eliciar: controle em malha fechada, set-point, perturbação |
| **Sensorial** | Exibir **dois gráficos** de resposta a uma mudança de set-point: (A) PID — overshoot de 20%, oscila, estabiliza em 30 min; (B) MPC — suave, sem overshoot, estabiliza em 15 min. Pergunta: "Qual vocêPrefere para controlar um reator?" |
| **Global** | **Mapa conceitual**: Modelo ML (Aulas 5-14) → Otimização (Aula 15) → **Controle Preditivo (Aula 16)** → Planta operando de forma autônoma. O controle é onde a modelagem encontra a operação. |
| **SJ** | **Cronograma** projetado: 0-10 min → Abertura; 10-35 min → Teoria (PID → MPC → ML+MPC); 35-75 min → Prática; 75-90 min → Discussão; 90-100 min → Fechamento + tarefa |
| **NT** | **Pergunta desafio**: *"O MPC 'enxerga' 30 min à frente. Se o modelo de predição erra em 10%, o MPC ainda acerta o set-point? O que acontece com a estabilidade?"* |

**Roteiro do professor:**

1. Recall — otimização de ponto vs. controle contínuo (2 min)
2. Gráficos PID vs MPC — diferença visual (3 min)
3. Mapa conceitual — onde o controle se encaixa (2 min)
4. Pergunta desafio + cronograma (3 min)

---

### 2. Teoria (25 min) — Do PID ao MPC com ML

| Aspecto | Atividade |
|---|---|
| **Bloom: Compreender** | Analogia: *"O PID é como dirigir olhando no retrovisor — reage ao erro passado. O MPC é como dirigir olhando pelo para-brisa — planeja a trajetória futura e ajusta o volante antes da curva."* |
| **Intuitivo** | Dedução dos conceitos: |
| | **PID:** $u(t) = K_p e(t) + K_i \int e(t) dt + K_d \frac{de}{dt}$. Três termos: proporcional (reage ao erro), integral (elimina offset), derivativo (antecipa tendência). **Limitação:** reativo, não sabe o que vai acontecer. |
| | **MPC (Model Predictive Control):** A cada instante de amostragem: (1) modelo prediz a saída nos próximos $N$ passos (horizonte de predição); (2) otimizador calcula $M$ ações de controle que minimizam o erro futuro; (3) aplica **só a primeira** ação; (4) repete no próximo instante. É um problema de otimização em tempo real. |
| | **MPC + ML:** O preditor pode ser um modelo de ML (XGBoost, LSTM) em vez de um modelo linear. Vantagem: captura não-linearidades que modelos lineares perdem. **Cuidado:** o ML deve ser rápido o suficiente para rodar a cada instante de amostragem. |
| **Verbal** | Explicação textual: "O PID é onipresente na indústria — simples, robusto, não precisa de modelo. O MPC é superior quando há restrições (válvula não pode abrir mais que 100%, taxa de variação limitada) e quando o processo tem atraso grande. Um MPC bem ajustado pode reduzir variabilidade em 30-50% comparado ao PID." |
| **Visual** | **Dois diagramas** nos slides: (1) Diagrama de blocos do MPC — Preditor + Otimizador + Planta; (2) MPC horizonte deslizante — mostrar janela de predição se movendo |
| **Sequencial** | **Algoritmo MPC no quadro:** |
| | 1. Medir $y_k$ (saída atual) |
| | 2. Usar modelo para predizer $\hat{y}_{k+1}, ..., \hat{y}_{k+N}$ |
| | 3. Resolver: $\min_{u_k} \sum_{i=1}^{N} (y_{sp} - \hat{y}_{k+i})^2 + \lambda \sum_{j=0}^{M} \Delta u_{k+j}^2$ |
| | 4. Aplicar $u_k$ na planta |
| | 5. $k = k+1$, voltar ao passo 1 |

**Fórmulas chave:**

$$
\text{PID: } u(t) = K_p e(t) + K_i \int_0^t e(\tau) d\tau + K_d \frac{de(t)}{dt}
$$

$$
\text{MPC: } \min_{u_k, ..., u_{k+M}} \sum_{i=1}^{N} (y_{sp} - \hat{y}_{k+i})^2 + \lambda \sum_{j=0}^{M} (\Delta u_{k+j})^2
$$

---

### 3. Prática (40 min)

#### 3.1. Exercício Guiado (20 min) — Bloom: Aplicar — Simular PID vs MPC

| Aspecto | Atividade |
|---|---|
| **Bloom: Aplicar** | Simular um CSTR com modelo conhecido (FOPDT). Implementar controle PID manual. Depois implementar MPC conceitual com `scipy.optimize` |
| **Ativo** | Duplas implementam: primeiro o PID, depois o MPC, comparam gráficos |
| **Reflexivo (2 min)** | Pausa: "O PID com sintonia perfeita chega perto do MPC? Em quais métricas?" |
| **Sequencial** | Algoritmo MPC implementado passo-a-passo |
| **Sensorial** | Dados simulados de um CSTR com dinâmica $K_p = -0.5$, $\tau = 10$, $\theta = 3$ |

**Enunciado:**

> Simule um CSTR com modelo FOPDT. Implemente:
>
> **Parte A — PID:** Com `simple_pid` ou manual, sintonize $K_p$, $K_i$, $K_d$ pelo método de Ziegler-Nichols. Aplique uma mudança de set-point de 50% para 60% e meça overshoot e tempo de estabilização.
>
> **Parte B — MPC conceitual:** Use o modelo FOPDT como preditor. A cada instante, resolva:
> ```python
> from scipy.optimize import minimize
> def mpc_step(y_current, setpoint, N=10):
>     def cost(u_seq):
>         y_pred = model.predict(y_current, u_seq, N)
>         return np.sum((setpoint - y_pred)**2) + 0.1*np.sum(np.diff(u_seq)**2)
>     res = minimize(cost, u0, bounds=[(0, 100)], method='SLSQP')
>     return res.x[0]
> ```
>
> **Compare:** overshoot, tempo de estabilização, esforço de controle ($\sum \Delta u^2$).

**Gabarito numérico:**

| Métrica | PID | MPC (N=10) |
|---|---|---|
| Overshoot | ~20% | < 5% |
| Tempo de estabilização (2%) | ~30 min | ~15 min |
| Esforço de controle | maior | menor (suave) |

#### 3.2. Exercício em Grupo (20 min) — Bloom: Analisar — Horizonte de Predição

| Aspecto | Atividade |
|---|---|
| **Bloom: Analisar** | Cada grupo testa um horizonte $N$ diferente e observa o impacto |
| **Ativo** | Grupos comparam resultados |
| **NT** | "Horizonte maior = resposta mais suave mas mais lenta. Qual o $N$ ótimo para rejeitar uma perturbação na alimentação?" |
| **SJ** | **Checklist:** [ ] PID sintonizado, [ ] MPC implementado, [ ] horizonte N testado, [ ] overshoot medido, [ ] conclusão |

**Enunciado:**

> Cada grupo testa um horizonte diferente:

| Grupo | $N$ (horizonte) | $M$ (ações) |
|---|---|---|
| A | 5 | 2 |
| B | 10 | 3 |
| C | 20 | 5 |
| D | 10 | 5 |

> Aplique uma **perturbação degrau** na alimentação no instante $t=50$ min. Qual horizonte rejeita a perturbação mais rápido? Qual custa menos esforço de controle?

---

### 4. Discussão (15 min)

| Tempo | Atividade |
|---|---|
| 5 min | **Ativo:** Grupos mostram gráficos — PID vs MPC |
| 5 min | **Bloom: Avaliar:** Professor media: "MPC com modelo imperfeito ainda funciona? Por quê?" (a realimentação corrige, horizonte deslizante redireciona). "Quando você usaria PID em vez de MPC?" (processos simples, sem restrições, custo computacional baixo) |
| 5 min | **Reflexivo:** "Escreva **1 processo** onde o MPC é claramente superior ao PID (justifique com atraso, restrições ou não-linearidade)" |

### 5. Fechamento e Tarefa (10 min)

| Tempo | Atividade |
|---|---|
| 3 min | **Síntese:** o professor retoma em 3 pontos no quadro — o que a aula provou · o que ela **não** prova · o que fica em aberto — fechando o objetivo declarado: *"Capacitar o aluno a compreender a evolução do controle de processos — do PID clássico ao MPC baseado em modelo — e simular uma malha MPC com preditor ML, comparando..."* |
| 3 min | **Disparo da Tarefa Pós-Aula:** leitura do enunciado e da rubrica, prazo explícito (**Antes da Aula 18 (7 dias)**) e dúvidas de interpretação resolvidas em sala, não por e-mail |
| 2 min | **Preview Aula 17:** "Na próxima aula, vamos trocar 'controle' por 'manutenção' — predizer quando um equipamento vai falhar. Manutenção Preditiva e RUL" |
| 2 min | **Ticket de saída:** cada aluno entrega, em 1 frase, sua resposta à pergunta-desafio da aula — porta de saída que o professor lê antes da próxima aula |

---

### 6. Tarefa Pós-Aula (Bloom: Criar)

**Enunciado:**

> Implemente um MPC que usa **um modelo LSTM** (da Aula 14) como preditor para controle de temperatura de um reator CSTR. Compare com PID. O LSTM é mais lento para avaliar — o MPC ainda roda em tempo real? (meça o tempo de cada otimização).
>
> **Trilha NT:** Adicione uma restrição de slew rate ($\Delta u_{max} = 2$) e uma restrição de temperatura máxima ($T_{max} = 200 °C$). O MPC respeita as restrições? O PID consegue?
>
> **Trilha SJ:** [ ] PID implementado, [ ] MPC implementado, [ ] horizonte N testado, [ ] gráficos comparativos, [ ] conclusão.

**Entrega:** Link do Google Colab. Prazo: Antes da Aula 18 (7 dias).

**Critérios de avaliação:**

| Critério | Peso |
|---|---|
| PID implementado corretamente | 20 % |
| MPC com preditor LSTM implementado | 25 % |
| Comparação justa PID vs MPC (métricas) | 25 % |
| Análise do custo computacional (tempo real?) | 15 % |
| Conclusão fundamentada | 15 % |
| Bônus NT: desafio extra implementado | +20 % |

---

## Materiais Necessários
- [ ] Slides — diagramas PID vs MPC, algoritmo MPC
- [ ] Notebook template — simulação FOPDT + PID + MPC
- [ ] Google Colab

## Bibliografia
- Referências
- SEBORG, D. et al. Process Dynamics and Control. 4ª ed. Wiley, 2016 — Cap 20 (MPC)


---

## Checklist de Verificação
- [x] Duração total = 100 min
- [x] 5 blocos: Abertura → Teoria → Prática → Discussão → Fechamento
- [x] Bloom: Lembrar → Compreender → Aplicar → Analisar
- [x] Felder-Silverman: 4 dimensões
- [x] MBTI: NT (horizonte ótimo) + SJ (checklist)
- [x] Gabarito numérico (PID vs MPC)
- [x] Código Python + expected output
- [x] Tarefa com trilhas NT/SJ
