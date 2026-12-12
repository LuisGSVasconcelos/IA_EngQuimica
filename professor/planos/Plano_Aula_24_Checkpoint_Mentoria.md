# Plano de Aula: Checkpoint e Mentoria do Projeto Prático — 100 min

**Disciplina:** Inteligência Artificial Aplicada à Engenharia Química  
**Tema:** Rodadas de mentoria para o Projeto Integrador — diagnóstico do estágio de cada equipe (problema, dados, baseline, modelo, overfitting) e ajuste do cronograma para a Etapa 2.  
**Objetivo Geral:** Oferecer mentoria personalizada equipe a equipe — validar a definição do problema, a qualidade e suficiência dos dados, o baseline, o diagnóstico de overfitting e os próximos passos — destravando dificuldades técnicas e realinhando o cronograma rumo à entrega final (Etapa 2 + Apresentação nas Aulas 29-30).

---

## Matriz Pedagógica

| Pilar | Abordagens nesta aula |
|---|---|
| **Bloom** | Lembrar (regras das etapas e do checklist) → Compreender (o que significa baseline, overfitting, métrica) → Aplicar (aplicar o checklist de diagnóstico ao próprio projeto) → Analisar (diagnosticar a lacuna entre treino e teste da própria equipe) → Avaliar (juízo sobre maturidade do projeto: pronto / parcial / destravado) → **Criar** (plano de ação revisado e cronograma ajustado; arquitetura alternativa na tarefa pós-aula) |
| **Felder-Silverman** | Ativo (cada equipe apresenta e roda o diagnóstico; demais equipes atuam como "mentores espelho") / Reflexivo (pausa individual de 2 min para anotar o feedback recebido e gravar o próximo passo pessoal); Sensorial (dados reais do dataset de cada equipe, RMSE/baseline numérico de planta) / Intuitivo (por que o overfitting acontece, validação de premissas físicas do target); Visual (dashboard de progresso do projeto, gráfico treino×teste, curva de aprendizado) / Verbal (apresentação oral + explicação estruturada de cada item do checklist); Sequencial (passo-a-passo do checklist de diagnóstico em ordem) / Global (mapa das 3 Etapas do projeto: Proposta+EDA → Modelo+Relatório → Apresentação, e onde cada equipe está) |
| **MBTI** | NT (questionamento "e se...?": modelo iria generalizar se a planta mudar de turno? trocar XGBoost por LSTM melhora o RMSE? fronteira de complexidade vs overfitting) + SJ (checklist estruturado de diagnóstico, critérios objetivos de avaliação, prazos e cronograma das etapas, agenda pré-definida de mentoria) |

---

## Desenvolvimento (100 min)

### 1. Abertura (10 min) — Dia de Destravar o Projeto

| Aspecto | Atividade |
|---|---|
| **Bloom: Lembrar** | Recall do estado do curso: "Etapa 1 (Proposta + EDA) já entregue; Etapa 2 (Modelo + Relatório) vence em breve; Etapa 3 (Apresentação) nas Aulas 29-30." Eliciar das equipes onde cada uma parou. |
| **Global** | **Mapa das 3 Etapas** no quadro: Proposta + EDA → Modelo + Relatório → Apresentação. Cada equipe marca um "PIN" no estágio atual — torna o progresso visível a todos. |
| **Visual** | **Dashboard de progresso** (tabela/planilha projetada) com colunas por equipe: problema✔, dados, EDA, baseline, modelo, validação, overfitting, próximos passos. |
| **SJ** | **Agenda rígida da aula** projetada: 0-10 Abertura; 10-30 Diagnóstico guiado; 30-80 Rodadas de mentoria (5×10 min); 80-90 Discussão; 90-100 Fechamento + tarefa. Regra de respeito aos turnos. |
| **NT** | **Pergunta desafio**: *"O objetivo de hoje não é 'ver quem está adiantado' — é descobrir o que está travando cada equipe e destravar. Um projeto travado em dados é diferente de um travado em modelo: o segundo é mais fácil de resolver. Qual destravamos primeiro?"* |

**Roteiro do professor:**

1. Abrir com o recall das 3 Etapas e marcar cada equipe no mapa (3 min)
2. Apresentar o dashboard de progresso e o que a aula vai diagnosticar (3 min)
3. Projetar a agenda/lucro dos turnos de mentoria e a pergunta desafio (2 min)
4. Reforçar o contrato de mentoria: "hoje vocês saem com plano, não com dúvida solta" (2 min)

---

### 2. Trabalho Guiado / Mentoria Coletiva (20 min) — O Checklist de Diagnóstico

| Aspecto | Atividade |
|---|---|
| **Bloom: Compreender** | Analogia do **check-up médico**: "Como o médico mede pressão, glicemia e colesterol antes de receitar, o projeto precisa de **diagnóstico padrão** antes de 'receitar' uma ação. Hoje o checklist é nosso exame." |
| **Verbal** | Explicação estruturada de cada item do checklist, com definição textual curta: problema bem definido, dados suficientes, baseline, modelo, validação cruzada, overfitting. |
| **Sequencial** | **Pipeline do diagnóstico** no quadro, em ordem: (1) Problema/target faz sentido físico? → (2) Dados ≥ 6 meses ou justificados? → (3) EDA e correlações? → (4) Baseline (linear/média) com RMSE? → (5) Modelo principal treinado? → (6) Validação cruzada? → (7) Overfitting (treino≫teste)? → (8) Próximos passos claros? |
| **Sensorial** | Exemplo numérico real de planta: *"Baseline = média histórica com RMSE 3,1%; seu XGBoost com RMSE 1,8% está bom? Sim, se a validação cruzada confirmar. XGBoost com RMSE 0,2% em treino e 3,9% em teste = overfitting clássico."* |
| **Intuitivo** | *"Por que o baseline importa? Porque um modelo ruim que derrota um baseline fraco não prova nada. O overfitting acontece quando o modelo 'decora' o dataset em vez de aprender a planta."* |
| **SJ** | **Checklist oficial da aula** projetado (base da rubrica) e entregue em folha a cada equipe — é o mesmo que orientará as rodadas. |

**Roteiro do professor:**

1. Percorrer o pipeline de 8 passos no quadro, definindo cada termo (8 min)
2. Explicar baseline e overfitting com o exemplo numérico (diapositivo com treino×teste) (6 min)
3. Distribuir a folha do checklist e demonstrar o preenchimento em UM caso fictício (3 min)
4. Esclarecer a dinâmica das rodadas: apresentação 3 min + perguntas 3 min + plano 4 min (3 min)

**Rubrica de avaliação / checklist de mentoria (preenchida por item):**

| Item | ✓ Pronto | ⚠ Parcial | ✗ A destravar |
|---|---|---|---|
| Problema bem definido | Target com sentido físico, pergunta clara | Pergunta ampla, target ambíguo | Sem pergunta nem target |
| Dados | ≥ 6 meses, limpos, documentados | Poucos/ruidosos, sem tratamento | Dados ausentes ou irrelevantes |
| Baseline | Linear/média com RMSE medido | Baseline estimado sem medir | Sem baseline |
| Modelo principal | Treinado com RMSE conhecido | Treinado, métrica não registrada | Não treinado |
| Validação cruzada | Aplicada e reportada | Aplicada mas incompleta | Não aplicada |
| Overfitting | Treino≈teste, diagnosticado | Gap grande, sem investigação | Não verificado |
| Próximos passos | Plano claro até a entrega | Plano vago | Sem plano |

---

### 3. Rodadas de Mentoria (50 min — 5 equipes × 10 min)

| Aspecto | Atividade |
|---|---|
| **Bloom: Aplicar + Analisar** | Cada equipe roda o checklist no **próprio projeto**, apresentando problema, dados, baseline, modelo, overfitting e a dificuldade atual; professor + turma perguntam e diagnosticam. |
| **Ativo** | Enquanto uma equipe apresenta, as demais atuam como **"mentores espelho"**: anotam 1 pergunta crítica e 1 sugestão (engajamento de toda a sala, não só do professor). |
| **Sensorial** | Equipes exibem dados reais: gráfico treino×teste, curva de aprendizado, RMSE do baseline vs modelo, amostra do dataset. A mentoria é **ancorada nos números**, não em impressões. |
| **NT** | Perguntas de destravamento lógico: *"Se a planta mudasse de turno, seu modelo generalizaria? Trocar XGBoost por LSTM reduziria o RMSE da sua série temporal? Onde está o limite de complexidade antes do overfitting?"* |
| **SJ** | Cada rodada fecha **sempre** com um plano registrado: checklist atualizado + próximo marco + prazo. O professor registra o compromisso da equipe. |
| **Reflexivo (2 min/equipe)** | Pausa individual: cada membro escreve *"1 ação que EU farei nesta semana + 1 dúvida restante"* na folha de mentoria. |

**Dinâmica por rodada (10 min):**

| Min | Atividade |
|---|---|
| 0-3 | Equipe apresenta (3 min): problema, dados, baseline, modelo, dificuldade atual |
| 3-6 | Professor + turma (mentores espelho) fazem perguntas críticas e sugerem destravamento |
| 6-8 | Professor consolida diagnóstico pela rubrica e define próximos passos com a equipe |
| 8-10 | Reflexivo individual (2 min) + registro do compromisso no cronograma da equipe |

**Roteiro do professor:**

1. Cronometrar os turnos de forma visível e manter o ritmo estrito (disciplina de tempo = respeito às equipes)
2. Em cada rodada: ouvir, perguntar, diagnosticar pela rubrica, sugerir 1 destravamento concreto, registrar compromisso e prazo
3. Coletar as perguntas críticas dos mentores espelho e devolvê-las à equipe
4. Registrar no dashboard o estado de cada item (✓/⚠/✗) para reavaliação na Aula 29

---

### 4. Discussão (10 min)

| Tempo | Atividade |
|---|---|
| 4 min | **Ativo / Bloom: Avaliar:** Síntese coletiva — quais dificuldades se repetiram? (dados sujos/insuficientes, baseline ausente, overfitting não diagnosticado). As equipes julgam a maturidade relativa do próprio projeto. |
| 4 min | **NT:** Debate aberto de destravamento avançado: séries temporais, arquiteturas alternativas (LSTM vs XGBoost vs híbrido), feature engineering, escolha de métrica. |
| 2 min | **Reflexivo:** *"Escreva 1 insight sobre o projeto do outro que você vai aplicar no seu."* |

**Roteiro do professor:**

1. Fechar o painel de dificuldades comuns e nomear os padrões (4 min)
2. Mediar o debate NT sobre arquiteturas e métricas (4 min)
3. Colher o insight reflexivo (2 min)

---

### 5. Fechamento e Tarefa (10 min)

| Aspecto | Atividade |
|---|---|
| **SJ** | **Cronograma ajustado para a Etapa 2** projetado/entregue, com marcos revisados e prazo explícito. Atendimento extra agendado para equipes com ✗ crítico. |
| **Global** | Reancorar: "cada equipe sai com um plano — o objetivo de hoje foi cumprido." |
| **Bloom: Criar (tarefa)** | Cada equipe atualiza o cronograma com base no feedback e envia por email; trilhas de aprofundamento NT/SJ |

**Tarefa Pós-Aula (Bloom: Criar):**

> **Tarefa (todas as equipes):** Com base no feedback da mentoria, atualizar o cronograma da Etapa 2 (marcos, responsáveis, prazos) e enviar por email até o fim da semana, anexando o checklist preenchido.
>
> **Trilha NT:** Equipes com modelo funcional — implementar e comparar **arquitetura alternativa** (ex.: LSTM vs XGBoost vs híbrido) e reportar o RMSE de validação cruzada de cada uma; justificar a escolha final.
>
> **Trilha SJ:** Revisar o relatório da Etapa 2 contra um roteiro estruturado (checklist de itens do relatório: contexto, dados, EDA, baseline, modelo, validação, conclusão) e preencher a versão final do checklist de diagnóstico com evidências.

**Entrega:** Email + anexo (cronograma + checklist). Prazo: fim da semana. Reavaliação do checkpoint na Aula 29.

**Critérios de avaliação:**

| Critério | Peso |
|---|---|
| Cronograma da Etapa 2 com marcos, responsáveis e prazos | 35 % |
| Checklist de diagnóstico preenchido com evidências | 35 % |
| Feedback da mentoria incorporado | 30 % |
| Bônus NT: desafio extra implementado | +20 % |

---

## Materiais Necessários

- [ ] Slides — dashboard de progresso, mapa das 3 Etapas, exemplo treino×teste / overfitting, cronograma da Etapa 2
- [ ] Folha impressa do **Checklist de Diagnóstico / Rubrica de mentoria** para cada equipe
- [ ] Planilha/dashboard de progresso por equipe (projetor)
- [ ] Cronômetro visível para os turnos de mentoria
- [ ] Notebooks e datasets dos projetos das equipes (para consulta durante as rodadas)
- [ ] Quadro branco + pilotos coloridos (mapa das Etapas, marcações por equipe)

## Bibliografia / Referências

- Referências
- GÉRON, A. Mãos à Obra: Aprendizado de Máquina com Scikit-Learn & TensorFlow. Alta Books, 2021 — Cap. 2 (validação cruzada, overfitting) e Cap. 6 (árvores/florestas)
- Documentação Oficial: Scikit-learn — Cross-validation e Model selection
- KUHN, M.; JOHNSON, K. Applied Predictive Modeling. Springer, 2013 — Cap. 4 (baseline e métricas)
- CHOLLET, F. Deep Learning with Python. Manning, 2017 — Cap. 6 (LSTM e séries temporais) — trilha NT


---

## Checklist de Verificação

- [x] Duração total = 100 min (10 + 20 + 50 + 10 + 10)
- [x] Formato oficina/mentoria: Abertura → Trabalho Guiado → Rodadas de Mentoria → Discussão → Fechamento e Tarefa
- [x] Bloom: Lembrar → Compreender → Aplicar → Analisar → Avaliar → Criar
- [x] Felder-Silverman: 4 dimensões representadas (Ativo/Reflexivo, Sensorial/Intuitivo, Visual/Verbal, Sequencial/Global)
- [x] MBTI: NT (destravamento lógico, arquiteturas alternativas) + SJ (checklist estruturado, cronograma, rubrica)
- [x] Roteiro do professor em todos os 5 blocos
- [x] Rubrica de avaliação / checklist de mentoria (substitui o gabarito numérico)
- [x] Tarefa pós-aula com trilhas NT/SJ, prazo e critérios
