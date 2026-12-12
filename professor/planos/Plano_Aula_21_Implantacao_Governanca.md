# Plano de Aula: Desafios de Implantação e Governança de IA — 100 min

**Disciplina:** Inteligência Artificial Aplicada à Engenharia Química  
**Tema:** Desafios reais de levar um modelo de ML da bancada à planta: qualidade de dados, conectividade (firewall, edge vs cloud), integração com PIMS/sistemas legados, plano de implantação em 4 fases, análise de ROI e framework de governança (aprovação, retreino, rollback com champion/challenger)  
**Objetivo Geral:** Capacitar o aluno a conduzir um modelo de ML do protótipo validado até a operação industrial, antecipando e mitigando as barreiras técnicas, econômicas e organizacionais — qualidade de dados, conectividade e legado — por meio de um plano de implantação em 4 fases, de uma análise de ROI realista e de um framework de governança que garanta aprovação, retreino e rollback seguros.

---

## Matriz Pedagógica

| Pilar | Abordagens nesta aula |
|---|---|
| **Bloom** | Lembrar → Compreender → Aplicar → Analisar → Avaliar → **Criar** |
| **Felder-Silverman** | Ativo (elaborar plano de implantação e resolver barreiras em grupos) / Reflexivo (pausa: "o modelo perfeito que nunca chegou à planta vale zero?"); Sensorial (dados reais de PIMS com falhas de comunicação, valores congelados, latência medida) / Intuitivo (ROI, risco, edge vs cloud, framework de governança); Visual (matriz de riscos, fluxograma de governança, cronograma das 4 fases) / Verbal (explicação de cada critério de aprovação e de cada barreira); Sequencial (dados → conectividade → integração → plano em 4 fases → ROI → governança) / Global (implantação é onde a teoria vira lucro — ou morre no firewall) |
| **MBTI** | NT (dilema: "modelo 98% preciso, mas os 2% de erro causam multa ambiental — implanta ou não?"; análise de ROI sob incerteza, 3 cenários) + SJ (checklist de governança: aprovação formal, versão, retreino agendado, rollback testado, champion/challenger documentado) |

---

## Desenvolvimento (100 min)

### 1. Abertura (10 min) — O Modelo Não Implanta Sozinho

| Aspecto | Atividade |
|---|---|
| **Bloom: Lembrar** | "O modelo está pronto, RMSE = 0.8%, alvo = 1.0%. **Por que o gerente ainda não aprovou a implantação?**" — eliciar: qualidade de dados, custo, risco, integração, resistência do operador |
| **Sensorial** | Caso real (anônimo): soft-sensor com $R^2=0.95$ em testes off-line, mas 3 meses tentando integrar com o PIMS legado (AS/400, só aceita CSV) e o projeto foi cancelado. Pergunta: "Onde o processo morreu?" |
| **Global** | **Mapa conceitual**: Modelo validado → Qualidade de dados → Conectividade (firewall/edge) → Integração (PIMS/legado) → Plano em 4 fases → ROI → Governança → **Operação**. O pipeline de ML é só 10% do esforço; o restante é engenharia de implantação. |
| **SJ** | **Cronograma** projetado: 0–10 min → Abertura; 10–35 min → Teoria; 35–75 min → Prática; 75–90 min → Discussão; 90–100 min → Fechamento + tarefa |
| **NT** | **Pergunta desafio**: *"Custo do retreino mensal = R$ 5.000. Benefício = R$ 3.000/mês. O projeto é viável? O que está faltando nessa conta?"* |

**Roteiro do professor:**

1. Recall do modelo pronto — "falta só clicar em deploy?" (2 min)
2. Caso real do soft-sensor cancelado — motivação (3 min)
3. Mapa conceitual: 10% modelo / 90% implantação (2 min)
4. Cronograma + pergunta desafio de ROI (3 min)

---

### 2. Teoria (25 min) — As Quatro Muralhas da Implantação

| Aspecto | Atividade |
|---|---|
| **Bloom: Compreender** | Analogia: *"O modelo é o novo motor; a planta é o carro de 30 anos. Não basta o motor ser bom — precisa caber no cofre, conversar com a injeção antiga e o motorista (operador) precisa confiar para apertar o botão. Implantar é um problema de engenharia de sistemas, não de ML."* |
| **Intuitivo** | Dedução das quatro muralhas e seus conceitos: |
| | **(1) Qualidade de dados:** 6 meses mínimos de histórico (cobrir sazonalidade e todas as condições); valores congelados (sensor travado em 4–20 mA = 50% da escala — o modelo aprende um valor "plástico"); OPC-UA caindo (~1% dos pacotes perdidos); timestamps desalinhados entre PIMS e DCS |
| | **(2) Conectividade:** Firewall bloqueia a porta do servidor de ML; latência planta → nuvem = 500 ms (aceitável para predição, fatal para controle); solução = **edge computing** (inferência local, na planta) vs **cloud** (centralizada, escalável) |
| | **(3) Integração com legado:** PLC dos anos 90, PIMS que só aceita CSV. A gambiarra real: modelo escreve CSV no servidor, PIMS lê o CSV a cada minuto. Trade-off: gambiarra rápida vs API robusta |
| | **(4) Governança:** Quem aprova o modelo? (engenheiro de processos, automação, operador, compliance). Frequência de retreino. O que fazer se o modelo falhar? Plano de rollback **obrigatório**. Framework **champion/challenger**: o modelo em produção (champion) compete com o novo (challenger) em shadow mode até provar superioridade |
| **Verbal** | Explicação textual: "O **drift** é o inimigo silencioso: a planta muda (catalisador degrada, trocam o trocador de calor) e o modelo, treinado no passado, começa a errar. Governança é o sistema que detecta o drift, agenda o retreino e, se o retreino falhar, reverte ao champion anterior." |
| **Visual** | **Três gráficos nos slides:** (1) Linha do tempo de valor congelado de um sensor vs medida real; (2) Matriz edge × cloud (latência × custo × manutenção); (3) Fluxograma de governança: monitorar → detectar drift → challenger → retreino → aprovação → **rollback** |
| **Sequencial** | **Pipeline no quadro:** (1) Coletar e auditar dados; (2) Garantir conectividade; (3) Integrar ao legado; (4) Implantar em 4 fases; (5) Avaliar ROI; (6) Governar (aprovar, retreinar, rollback) |

**Fórmula chave (champion/challenger):**

$$
\text{Implantar challenger} \iff \text{MSE}_{challenger}^{shadow} < \text{MSE}_{champion} - \varepsilon
$$

Onde $\varepsilon$ é a margem de segurança exigida (ex.: 10%) para evitar "melhorias" que não superam o ruído da planta.

---

### 3. Prática (40 min)

#### 3.1. Exercício Guiado (20 min) — Bloom: Aplicar — Plano de Implantação em 4 Fases

| Aspecto | Atividade |
|---|---|
| **Bloom: Aplicar** | Construir o plano de implantação em 4 fases para o soft-sensor da coluna de destilação (retomada da Aula 8), preenchendo riscos e mitigação em cada fase |
| **Ativo** | Duplas preenchem a tabela das 4 fases: (1) **Validação off-line** com dados históricos — risco: dados velhos não refletem a planta atual; (2) **Teste em paralelo** (shadow) — o modelo roda mas não influencia; comparar com o sensor real; (3) **Operação assistida** — o modelo sugere, o operador valida antes de agir; (4) **Autônoma** — o modelo atua, com monitoramento contínuo e rollback pronto |
| **Reflexivo (2 min)** | Pausa: "Por que pular a fase 2 (shadow) é a maior fonte de acidente em implantação? Que falha o shadow mode pegaria antes do operador sofrer as consequências?" |
| **Sequencial** | Tabela de 4 linhas com colunas: Fase / Ação / Risco / Mitigação / Critério para avançar |
| **Sensorial** | Dados reais do shadow test: o modelo erra 2% no dia 1, mas o sensor real da planta também oscila 1.5% — o "erro" é aceitável? |

**Enunciado:**

> Para o soft-sensor de composição do destilado (Aula 8), complete o plano de implantação em 4 fases. Para cada fase, nomeie **um risco** e **uma mitigação**, e defina o **critério objetivo** para avançar à fase seguinte:
>
> 1. **Fase 1 — Off-line:** validar com 6 meses de histórico. *Critério?*
> 2. **Fase 2 — Shadow:** modelo roda em paralelo, sem influenciar. O que comparamos para aprovar? *Critério?*
> 3. **Fase 3 — Assistida:** modelo sugere, operador valida. Que métrica medimos? *Critério?*
> 4. **Fase 4 — Autônoma:** modelo atua. O que precisa estar pronto ANTES de ligar? *Critério de rollback?*

**Gabarito numérico (referência):** Fase 1: MAPE ≤ 2% sobre dados não vistos; Fase 2: diferença máx. vs sensor real ≤ 1.5% por 30 dias; Fase 3: ≥ 85% das sugestões aceitas sem correção; Fase 4: tempo de rollback < 5 min e erro de monitor ≥ 3% dispara reversão automática ao champion anterior.

#### 3.2. Exercício em Grupo (20 min) — Bloom: Analisar — Análise de ROI e Barreiras Reais

| Aspecto | Atividade |
|---|---|
| **Bloom: Analisar** | 4 grupos, cada um defende **uma barreira real** e apresenta solução em 2 min |
| **Ativo** | Grupos: (A) **PIMS não aceita API** (só CSV) — como integrar sem gambiarra?; (B) **Só 2 meses de dados** — como validar sem 6 meses?; (C) **Custo nuvem vs edge** — calcular e justificar a escolha; (D) **Operadores resistentes** — não confiam no modelo — como construir confiança? |
| **NT** | Calcular ROI em 3 cenários: reduzir variabilidade do produto reduz perdas. Dados: produção = 100.000 t/ano de destilado a R$ 800/t. Cenário otimista reduz 0.5% de perdas, realista 0.25%, pessimista 0.1%. |
| **SJ** | **Checklist:** [ ] dados auditados, [ ] conectividade resolvida, [ ] integração legado, [ ] 4 fases definidas, [ ] ROI calculado, [ ] plano de rollback, [ ] aprovação documentada |

**Enunciado:**

> Grupo (C): A inferência pode rodar edge (R$ 12.000/mês, latência 50 ms) ou cloud (R$ 4.000/mês, latência 500 ms). O controle exige resposta < 200 ms e há risco de queda de internet na planta. **Qual a escolha e por quê?**
>
> Grupo (A)–(B)–(D): apresente na barreira sorteada a causa raiz e a solução de engenharia, com critério de sucesso.

**Gabarito numérico (ROI):** Produção anual perdida hoje (0.5% de perdas): 100.000 × 0.008 × 0.005 = R$ 4.000.000. O problema fornece a fração de perdas; assumindo perda evitável base = 0.8% do faturamento (R$ 80.000.000 × 0.008 = R$ 640.000/ano). Redução realista (0.25% sobre a fração base) ≈ economia de **R$ 160.000/ano**. Custo total de implantação + operação (edge, retreino, equipe) ≈ R$ 96.000/ano. **ROI anual ≈ 1.67× (67%)**, payback ≈ 7 meses — viável. (Valores ajustáveis pelo docente; o aluno deve chegar a um ROI > 1 e recomendar edge pela latência, mesmo com custo maior.)

---

### 4. Discussão (15 min)

| Tempo | Atividade |
|---|---|
| 5 min | **Ativo:** Cada grupo apresenta a barreira e a solução em 2 min; classe anota as "armadilhas" comuns |
| 5 min | **Bloom: Avaliar:** "O modelo 98% preciso, mas cujos 2% de erro causam multa ambiental — implanta ou não? O que muda se o erro for 'seguro' (perda de eficiência) vs 'caro' (multa, segurança)?" (resposta: governança classifica risco por severidade, exige fallback e homologação) |
| 5 min | **Reflexivo:** "Escreva **1 razão** pela qual um modelo ótimo falha na fábrica — e 1 mitigação para ela" |

### 5. Fechamento e Tarefa (10 min)

| Tempo | Atividade |
|---|---|
| 3 min | **Síntese:** o professor retoma em 3 pontos no quadro — o que a aula provou · o que ela **não** prova · o que fica em aberto — fechando o objetivo declarado: *"Capacitar o aluno a conduzir um modelo de ML do protótipo validado até a operação industrial, antecipando e mitigando as barreiras técnicas, econômicas e..."* |
| 3 min | **Disparo da Tarefa Pós-Aula:** leitura do enunciado e da rubrica, prazo explícito (**Antes da Aula 23 (7 dias)**) e dúvidas de interpretação resolvidas em sala, não por e-mail |
| 2 min | **Preview da Aula 22:** "Na próxima aula, vamos fechar o curso: ética, limites e o papel do engenheiro químico na era da IA."
| 2 min | **Ticket de saída:** cada aluno entrega, em 1 frase, sua resposta à pergunta-desafio da aula — porta de saída que o professor lê antes da próxima aula |

---

### 6. Tarefa Pós-Aula (Bloom: Criar) — Plano de Implantação de 1 Página

**Enunciado:**

> Elabore um **plano de implantação de 1 página** para um modelo de sua escolha (ex.: predição de ponto de fulgor, soft-sensor de viscosidade, MPC assistido por ML). Inclua, obrigatoriamente:
>
> 1. **As 4 fases** com risco e mitigação de cada uma
> 2. **Análise de ROI** em 3 cenários (otimista: 20% de redução de variabilidade; realista: 10%; pessimista: 5%) — assuma produção, preço e custos e apresente os cálculos
> 3. **Framework de governança**: quem aprova, frequência de retreino, e o plano de rollback com estratégia **champion/challenger**
> 4. **Critérios de sucesso** mensuráveis para cada fase
>
> **Trilha NT:** Inclua a análise de sensibilidade do ROI: como varia se o custo de retreino dobrar ou se a economia realista cair pela metade? O projeto ainda é viável?
>
> **Trilha SJ:** Checklist entregável: [ ] 4 fases, [ ] ROI 3 cenários, [ ] governança (aprovação/retreino/rollback), [ ] champion/challenger, [ ] critérios de sucesso, [ ] 1 página (limite rigoroso).

**Entrega:** PDF de 1 página + planilha de ROI. Prazo: Antes da Aula 23 (7 dias).

**Critérios de avaliação:**

| Critério | Peso |
|---|---|
| 4 fases com risco e mitigação | 25 % |
| Análise de ROI (3 cenários, cálculos) | 25 % |
| Governança (aprovação, retreino, rollback) | 20 % |
| Critérios de sucesso por fase | 15 % |
| Limite de 1 página respeitado | 15 % |
| Bônus NT: desafio extra implementado | +20 % |

---

## Materiais Necessários
- [ ] Slides — muralhas da implantação, matriz edge × cloud, fluxograma de governança
- [ ] Planilha de ROI modelo (3 cenários) para o exercício em grupo
- [ ] Template do plano de implantação em 4 fases (tabela preenchível)
- [ ] Caso de estudo do soft-sensor cancelado (anônimo) e dados de shadow test
- [ ] Checklist de governança impresso (aprovadores, versão, retreino, rollback)

## Bibliografia / Referências
- Referências
- GÉRON, A. Mãos à Obra: Aprendizado de Máquina com Scikit-Learn, Keras e TensorFlow. Alta Books, 2021 — Cap. 2 (preparação de dados) e Cap. 16 (implantação)
- SCULLEY, D. et al. Hidden Technical Debt in Machine Learning Systems. Advances in Neural Information Processing Systems (NIPS), 2015, p. 2503–2511. Texto fundador sobre o custo oculto de manter ML em produção.
- MLOps / Implantação: Documentação oficial (MLflow, Kubeflow) e guias de model deployment & monitoring — abordam retreino, drift e champion/challenger
- 12-Factor Apps e boas práticas de edge computing aplicadas a plantas industriais (fontes dos fornecedores de PIMS/DCS)


---

## Checklist de Verificação
- [x] Duração total = 100 min
- [x] 5 blocos: Abertura → Teoria → Prática → Discussão → Fechamento
- [x] Bloom: Lembrar → Compreender → Aplicar → Analisar → Avaliar → Criar
- [x] Felder-Silverman: 4 dimensões representadas (Ativo/Reflexivo, Sensorial/Intuitivo, Visual/Verbal, Sequencial/Global)
- [x] MBTI: NT (dilema ético/econômico, ROI sob incerteza) + SJ (checklists de governança e entregáveis)
- [x] Prática com 3.1 Exercício Guiado (Aplicar) e 3.2 Exercício em Grupo (Analisar)
- [x] Gabarito numérico (ROI e critérios das 4 fases)
- [x] Roteiro do professor no bloco de Abertura
- [x] Tarefa pós-aula (Criar) com trilhas NT/SJ
- [x] 4 fases de implantação, ROI, e framework champion/challenger cobertos
