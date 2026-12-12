# Plano de Aula: Ética, Segurança Industrial e Responsabilidade — 100 min

**Disciplina:** Inteligência Artificial Aplicada à Engenharia Química  
**Tema:** Viés em dados de processo (sazonalidade, regime operacional), hierarquia de controle de riscos, segurança de dados operacionais (OT/ICS) e framework ético de IA na indústria química  
**Objetivo Geral:** Capacitar o aluno a reconhecer e mitigar vieses em dados de processo, posicionar a IA dentro da hierarquia de controle de riscos, proteger dados operacionais (OT/ICS) e empregar um framework ético (transparência, responsabilidade, robustez) para decidir quem responde por decisões automatizadas — onde um erro de modelo pode causar acidentes ambientais.

---

## Matriz Pedagógica

| Pilar | Abordagens nesta aula |
|---|---|
| **Bloom** | Lembrar → Compreender → Aplicar → Analisar → Avaliar → **Criar** |
| **Felder-Silverman** | Ativo (debate ético em grupos com papéis: engenheiro de IA, operador, gerente, auditor) / Reflexivo (pausa: "quem assina a responsabilidade por uma decisão automatizada?"); Sensorial (casos reais de acidentes — Bhopal, Flixborough — e erros de soft-sensor na rotina da planta) / Intuitivo (hierarquia de controle de riscos, framework ético, conceito de drift de dados); Visual (pirâmide hierarquia de riscos, diagrama de decisão humano-IA, curva de drift treino vs produção); Verbal (explicação de cada termo do framework ético e de cada nível da hierarquia); Sequencial (dados viésados → detectar drift → hierarquia de riscos → segurança OT/ICS → framework ético → política) / Global (IA na segurança industrial = "piloto de apoio, nunca piloto automático da planta") |
| **MBTI** | NT (dilemas de otimização: modelo que maximiza lucro mas viola norma ambiental — qual o trade-off ético? quem responde pela fronteira?) + SJ (checklist de segurança: responsabilidades, procedimento de exceção, barreiras de proteção, política interna de uso de IA) |

---

## Desenvolvimento (100 min)

### 1. Abertura (10 min) — Quem Assina a Responsabilidade?

| Aspecto | Atividade |
|---|---|
| **Bloom: Lembrar** | "Até agora os modelos **predizem** e **otimizam** variáveis de processo. **E se o modelo errar e o erro custar uma vida, ou causar um vazamento?** Quem é responsável?" — eliciar: engenheiro de dados, de processo, operador, gerente, empresa |
| **Sensorial** | Caso real: **Tesla Autopilot** — acidente fatal, quem foi responsabilizado? Tradução para a EQ: soft-sensor erra composição do destilado → produto fora de especificação → multa ambiental. Pergunta: "Um erro que custa R$ 50k em multa é diferente de um que causa uma explosão?" |
| **Global** | **Mapa conceitual**: Dados de processo (viésados) → Modelo de IA → Decisão automatizada → Impacto na segurança → **Responsabilidade humana**. Diferente das aulas anteriores: aqui o "output" não é um número, é uma **responsabilidade**. |
| **SJ** | **Cronograma** projetado: 0-10 min → Abertura; 10-35 min → Teoria; 35-75 min → Prática; 75-90 min → Discussão; 90-100 min → Fechamento + tarefa |
| **NT** | **Pergunta desafio**: *"Quem assina a ART (Anotação de Responsabilidade Técnica) do modelo de IA? O engenheiro de dados, o de processos, ou o gerente da planta? Soa estranho, não? Na engenharia, sempre alguém assina."* |

**Roteiro do professor:**

1. Recall dos modelos preditivos/otimizadores — "e se o modelo errar?" (2 min)
2. Caso Tesla/soft-sensor — traduzir para a EQ (3 min)
3. Mapa conceitual: dados → modelo → decisão → responsabilidade (2 min)
4. Cronograma + pergunta desafio da ART (3 min)

---

### 2. Teoria (25 min) — Viés, Riscos e Ética

| Aspecto | Atividade |
|---|---|
| **Bloom: Compreender** | Analogia: *"Um modelo treinado só no verão é como um casaco de verão usado num inverno — serve, mas deixa você passar frio. O dado de treino define o mundo que o modelo conhece. Se o mundo muda (sazonalidade, regime), o modelo fica cego."* |
| **Intuitivo** | Dedução dos conceitos: |
| | **Viés por sazonalidade:** Dados de 2 meses de verão → modelo falha no inverno (refrigeração de torre de resfriamento, condensação). **Viés por regime operacional:** Dados só de operação estável → modelo falha em start-ups, transições e paradas. **Como detectar:** comparar distribuição treino vs produção (drift — ex.: PSI, KS-test). |
| | **Hierarquia de controle de riscos:** (1) **Eliminar** o risco; (2) **Solução de engenharia** (alívio de pressão, instrumentação de segurança); (3) **IA como suporte, nunca substituição** da proteção instrumentada; (4) **Procedimentos administrativos/permissão de trabalho**; (5) **EPI**. A IA situa-se no nível 3 — ela gera recomendações e alarmes, não é barreira final de segurança. |
| | **Segurança de dados operacionais (OT/ICS):** Dados operacionais são propriedade intelectual da empresa. Vazar perfil de operação, limites de controle e receitas = risco competitivo e risco de segurança. Hardening de rede OT, segmentação IT/OT, controle de acesso, criptografia. |
| | **Framework ético:** **Transparência** (o modelo é explicável? dá para justificar a decisão?); **Responsabilidade** (quem responde — pessoa física e jurídica?); **Robustez** (funciona fora da faixa de treino? sobrevive ao drift?); **Privacidade** (dados de processo/sensores anonimizados?). |
| **Verbal** | Explicação textual: "Na engenharia química sempre houve responsabilidade: relatório de riscos, ART, NR-13, NR-20. A IA não elimina responsabilidade — ela **transfere e transforma**. O perigo é o modelo virar uma 'caixa-preta' que decide sem que ninguém consiga assinar por ela." |
| **Visual** | **Três diagramas nos slides:** (1) **Pirâmide** da hierarquia de controle de riscos com a IA marcada no nível 3; (2) **Curva de drift**: distribuição treino vs produção sobreposta (verão vs inverno); (3) **Diagrama de decisão humano-IA**: modelo sugere → humano valida → ação na planta. |
| **Sequencial** | **Pipeline no quadro:** (1) Coleta de dados → auditar viés/sazonalidade; (2) Treinar com mitigação de viés; (3) Monitorar drift em produção; (4) Posicionar a IA na hierarquia de riscos; (5) Definir responsabilidade + barreiras de segurança; (6) Documentar política de uso. |

**Fórmula chave (detecção de drift — PSI):**

$$
PSI = \sum_{i} (\%\text{treino}_i - \%\text{produção}_i) \cdot \ln\left(\frac{\%\text{treino}_i}{\%\text{produção}_i}\right)
$$

PSI < 0.1 → estável; 0.1–0.25 → alerta; > 0.25 → drift significativo (re-treinar, investigar).

---

### 3. Prática (40 min)

#### 3.1. Exercício Guiado (20 min) — Bloom: Aplicar — Análise de Viés e Hierarquia de Riscos

| Aspecto | Atividade |
|---|---|
| **Bloom: Aplicar** | Aplicar o framework de auditoria de viés a um caso concreto e decidir se o modelo pode ser implantado |
| **Ativo** | Em duplas, inspecionam o dataset `torre_resfriamento_12m.csv` (12 meses de dados) e calculam drift sazonal de temperatura/umidade |
| **Reflexivo (2 min)** | Pausa: "E se o modelo fosse treinado só com os últimos 3 meses? Que regime da torre ele nunca viu? Consequências?" |
| **Sequencial** | Roteiro numerado: carregar dados → separar por estação → comparar distribuições → classificar viés → propor mitigação |
| **Sensorial** | Dataset real de torre de resfriamento com coluna de mês/estação, temperatura de entrada, vazão, eficiência |

**Enunciado:**

> Usando o dataset `torre_resfriamento_12m.csv`, audite o viés do modelo de predição de eficiência da torre de resfriamento:
>
> 1. Carregue os dados e separe em treino (meses de verão) e produção (meses de inverno)
> 2. Calcule o PSI entre a distribuição de temperatura de entrada no treino e na produção
> 3. Classifique: o modelo generaliza para o inverno, ou sofre **viés por sazonalidade**?
> 4. Posicione a mitigação na hierarquia de controle de riscos — o modelo pode decidir sozinho, ou deve operar como **suporte com validação humana**?

**Rubrica de avaliação** (sem cálculo numérico fechado — avalia-se o raciocínio e a decisão):

| Critério | Insuficiente | Adequado | Excelente |
|---|---|---|---|
| Cálculo/comparador de drift | Não comparou distribuições | Calculou PSI e classificou | Quantificou e justificou limite |
| Identificação de viés | Não reconhece sazonalidade | Reconhece verão × inverno | Liga à física da torre e ao regime |
| Posição na hierarquia | IA decide sozinha | Sugere suporte com validação | Define barreiras completas + procedimento |

#### 3.2. Exercício em Grupo (20 min) — Bloom: Analisar — Debate: Soft-sensor Erra 2%

| Aspecto | Atividade |
|---|---|
| **Bloom: Analisar** | Grupo analisa um caso real de decisão automatizada e negocia salvaguardas |
| **Ativo** | Debate com **4 papéis** — (A) Engenheiro de IA (quer implantar), (B) Operador (não confia), (C) Gerente de produção (quer redução de custo), (D) Auditor de segurança (quer barreiras). Pergunta: "Implanta? Com quais salvaguardas? Quem assina?" |
| **NT** | "O modelo otimiza eficiência e reduz custo, mas erra 2% das vezes. Erro para baixo = produto fora de especificação (multa R$ 50k); erro para cima = alarme falso → operador perde confiança → desliga o modelo. Qual é o trade-off ético? Existe decisão 'ótima' num dilema como esse?" |
| **SJ** | **Checklist de segurança:** [ ] responsável nomeado, [ ] procedimento de exceção, [ ] barreira de proteção instrumentada independente, [ ] monitoramento de drift, [ ] registro/log da decisão, [ ] política interna escrita |

---

### 4. Discussão (15 min)

| Tempo | Atividade |
|---|---|
| 5 min | **Ativo:** Cada grupo conclui: implanta, não implanta, ou implanta com condições? Registra os 3 pontos inegociáveis |
| 5 min | **Bloom: Avaliar:** "O aluno responsável por validar decisões automatizadas deve ser o engenheiro de IA, o de processos ou o gerente da planta? Há resposta correta? O que muda se o modelo interromper uma coluna de destilação sem confirmação?" (resposta: responsabilidade compartilhada e documentada; auditoria registra a decisão) |
| 5 min | **Reflexivo:** "Escreva **1 barreira de segurança** que você nunca deixaria uma IA controlar sozinha na sua planta — e por quê." |

### 5. Fechamento e Tarefa (10 min)

| Tempo | Atividade |
|---|---|
| 3 min | **Síntese:** o professor retoma em 3 pontos no quadro — o que a aula provou · o que ela **não** prova · o que fica em aberto — fechando o objetivo declarado: *"Capacitar o aluno a reconhecer e mitigar vieses em dados de processo, posicionar a IA dentro da hierarquia de controle de riscos, proteger dados operacionais..."* |
| 3 min | **Disparo da Tarefa Pós-Aula:** leitura do enunciado e da rubrica, prazo explícito (**Antes da Aula 24 (7 dias)**) e dúvidas de interpretação resolvidas em sala, não por e-mail |
| 2 min | **Preview da Aula 23:** "Na próxima aula, vamos transformar essas preocupações éticas em prática: como documentar e governar um projeto de IA do início ao fim — o MLOps responsável." |
| 2 min | **Ticket de saída:** cada aluno entrega, em 1 frase, sua resposta à pergunta-desafio da aula — porta de saída que o professor lê antes da próxima aula |

---

### 6. Tarefa Pós-Aula (Bloom: Criar)

**Enunciado:**

> Redija um parágrafo de **"Política de Uso de IA"** para uma planta química, respondendo: quando o modelo decide sozinho? Quando o humano valida? Quem assina a responsabilidade? Que barreiras de segurança protegem a operação? Fundamente na hierarquia de controle de riscos e no framework ético (transparência, responsabilidade, robustez).
>
> **Trilha NT:** Desenhe um **fluxograma de decisão** para exceções — modelo sugere → operador valida → supervisor autoriza → registro em log. Inclua o caso do modelo que pede interromper a coluna de destilação.
>
> **Trilha SJ:** Monte o **checklist operacional** de implantação responsável: [ ] drift monitorado, [ ] procedimento de exceção, [ ] responsável assinado, [ ] barreira independente, [ ] log de decisões, [ ] treinamento dos operadores.

**Entrega:** Texto (500–700 palavras) em documento compartilhado. Prazo: Antes da Aula 24 (7 dias).

**Critérios de avaliação:**

| Critério | Peso |
|---|---|
| Responde às 4 perguntas centrais | 25 % |
| Fundamenta na hierarquia de controle de riscos | 25 % |
| Usa framework ético (transparência, responsabilidade, robustez) | 25 % |
| Clareza e extensão (500-700 palavras) | 25 % |
| Bônus NT: desafio extra implementado | +20 % |

---

## Materiais Necessários
- [ ] Slides — pirâmide de riscos, diagrama de decisão humano-IA, curva de drift
- [ ] Notebook template — análise de drift (PSI) com dataset de torre de resfriamento
- [ ] Dataset: `torre_resfriamento_12m.csv`
- [ ] Cartões de papéis para o debate (A/B/C/D)

## Bibliografia / Referências
- Referências
- GÉRON, A. Mãos à Obra. Alta Books, 2021 — Cap 2 (dados e viés)
- JOBIN, A.; IENCA, M.; VAYENA, E. The global landscape of AI ethics guidelines. Nature Machine Intelligence, v. 1, p. 389–399, 2019.
- IEEE. Ethically Aligned Design — frameworks de transparência e responsabilidade
- CCPS (AIChE). Guidelines for Process Safety Metrics — hierarquia de controle de riscos
- NIST SP 800-82. Guide to Industrial Control Systems (ICS) Security — segurança OT/ICS
- Documentação: Scipy stats — KS-test


---

## Checklist de Verificação
- [x] Duração total = 100 min
- [x] 5 blocos: Abertura → Teoria → Prática → Discussão/Fechamento → Tarefa
- [x] Bloom: Lembrar → Compreender → Aplicar → Analisar → Avaliar → Criar
- [x] Felder-Silverman: 4 dimensões (Ativo/Reflexivo, Sensorial/Intuitivo, Visual/Verbal, Sequencial/Global)
- [x] MBTI: NT (dilema/debate ético) + SJ (checklist de segurança)
- [x] Prática com 3.1 Exercício Guiado (Aplicar) + 3.2 Exercício em Grupo (Analisar)
- [x] Rubrica de avaliação no lugar de gabarito numérico (sem cálculo fechado)
- [x] Roteiro do professor
- [x] Tarefa pós-aula com trilhas NT/SJ
- [x] Exemplos de Engenharia Química (torre de resfriamento, soft-sensor, destilação)
