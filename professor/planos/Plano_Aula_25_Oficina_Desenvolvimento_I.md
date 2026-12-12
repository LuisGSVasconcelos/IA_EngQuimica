# Plano de Aula: Oficina de Desenvolvimento I — 100 min

**Disciplina:** Inteligência Artificial Aplicada à Engenharia Química  
**Tema:** Oficina de Desenvolvimento I do Projeto Integrador — trabalho guiado em equipes na pipeline de dados do projeto prático: limpeza de dados, EDA final, feature engineering e treinamento do baseline, com mentoria individual (15 min/equipe)  
**Objetivo Geral:** Garantir, sob supervisão do professor, que todas as equipes concluam as etapas de preparação de dados (limpeza, EDA final, features) e treinem um primeiro modelo baseline com métrica documentada — desbloqueando avanços, corrigindo erros de abordagem em tempo real e validando o progresso individual de cada equipe rumo ao Projeto Integrador final.

---

## Matriz Pedagógica

| Pilar | Abordagens nesta aula |
|---|---|
| **Bloom** | Lembrar → Compreender → Aplicar → Analisar → Avaliar → **Criar** |
| **Felder-Silverman** | Ativo (100% hands-on: cada equipe executa no próprio notebook do projeto) / Reflexivo (pausa: "que feature ainda não tentei? esse baseline é o melhor que consigo?; que erro sistemático de limpeza passou despercebido?"); Sensorial (dados concretos e específicos do processo de cada equipe, valores reais de planta) / Intuitivo (a escolha da arquitetura e a decisão de quais features importam); Visual (gráficos de EDA final, distribuições antes/depois da limpeza, matriz de correlação, curva de aprendizado do baseline) / Verbal (cada equipe explica oralmente a decisão de limpeza e feature engineering); Sequencial (limpeza → EDA → features → baseline → documentação de métrica) / Global (cada etapa conectada à visão do projeto completo: do dado bruto ao modelo que responde à pergunta de engenharia) |
| **MBTI** | NT (explorar features não-óbvias de relevância física, testar arquitetura alternativa para além do baseline, questionar a causalidade: essa feature faz sentido no mecanismo do processo?) + SJ (checklist estruturado: [ ] dados limpos e verificados, [ ] EDA finalizada com gráficos, [ ] features criadas e documentadas, [ ] baseline treinado, [ ] métrica RMSE/MAE documentada, [ ] pipeline versionada no Colab) |

---

## Desenvolvimento (100 min)

### 1. Abertura (10 min) — Meta da Oficina e Organização das Equipes

| Aspecto | Atividade |
|---|---|
| **Bloom: Lembrar → Aplicar** | "Nas últimas aulas dominamos limpeza, EDA, features e treinamento. **Hoje aplicamos tudo no nosso Projeto Integrador.**" Eliciar com o que cada etapa resolve no projeto |
| **SJ** | **Cronograma projetado:** 0-10 min → Abertura e meta da oficina; 10-75 min → Trabalho guiado em equipes (limpeza/EDA/features + baseline) com mentoria de 15 min/equipe; 75-90 min → Discussão; 90-100 min → Fechamento e tarefa |
| **SJ** | **Meta explícita no quadro:** "Ao final da aula: dados limpos, EDA finalizada, features criadas, baseline treinado e RMSE documentado." Cada equipe recebe o **checklist de entrega** |
| **Global** | **Mapa do percurso:** Dado bruto → Limpeza → EDA final → Feature engineering → Baseline treinado → Métrica documentada → (próximas aulas: arquitetura final, tuning, resultados) |
| **NT** | **Pergunta desafio:** *"Um baseline rápido e 'ingênuo' muitas vezes vale mais do que um modelo sofisticado mal-treinado. O que o baseline nos ensina antes de partirmos para modelos complexos?"* |

**Roteiro do professor:**

1. Definir a meta da oficina e o que cada equipe deve entregar ao final (3 min)
2. Distribuir/distribuir impresso ou no chat o checklist de entrega por equipe (2 min)
3. Apresentar o mapa do percurso e conectar cada etapa à aula de hoje (3 min)
4. Definir a ordem e o rodízio da mentoria individual (15 min/equipe) (2 min)

---

### 2. Trabalho Guiado — Limpeza de Dados e EDA Final (30 min)

> Professor circula entre as equipes; cada equipe trabalha no próprio notebook do projeto. Primeira rodada de mentoria rápida (5 min/equipe) para desbloquear a limpeza.

| Aspecto | Atividade |
|---|---|
| **Bloom: Aplicar** | Cada equipe executa e valida a **limpeza de dados** do dataset do projeto: checagem de nulos, outliers, tipos, unidades, duplicados, inconsistências de timestamps |
| **Sensorial** | Trabalhar com os valores reais e específicos do seu processo (pressões, temperaturas, vazões, composições do dataset da própria equipe) |
| **Visual** | Gerar gráficos **antes/depois** da limpeza: distribuições, boxplots de outliers, série temporal com lacunas marcadas |
| **Bloom: Analisar** | Cada equipe conduz a **EDA final**: estatísticas descritivas, matriz de correlação, análise de variáveis relevantes para a pergunta do projeto |
| **SJ** | **Checklist da etapa:** [ ] nulos tratados e justificados, [ ] outliers tratados (e não apenas removidos cegamente), [ ] tipos/unidades consistentes, [ ] gráficos de EDA gerados, [ ] 1 página de insights escritos |
| **Reflexivo (5 min)** | Pausa moderada pelo professor: "Que erro sistemático de limpeza sua equipe quase cometeu? O que a EDA revelou que você não esperava?" |

**Roteiro do professor:**

1. Rodada 1 de mentoria (5 min/equipe): conferir nulos, outliers, tipos e a pergunta de engenharia do projeto
2. Circular: corrigir abordagens erradas em tempo real (ex.: remover todos os outliers sem justificativa)
3. Pausa reflexiva coletiva aos ~15 min para alinhar padrão de qualidade
4. Apoiar a geração dos gráficos de EDA e os insight escritos
5. Registrar o estado de cada equipe (feito / em andamento / travado) para a mentoria individual

---

### 3. Feature Engineering + Baseline com Mentoria Individual (40 min)

> Mentoria individual de 15 min/equipe, respeitando a ordem definida na abertura. Enquanto uma equipe é atendida, as demais continuam sozinhas.

| Aspecto | Atividade |
|---|---|
| **Bloom: Criar** | Cada equipe cria **features** específicas do seu processo: variáveis defasadas (lags), médias móveis, razões/combinações de variáveis com sentido físico, sinais de regime |
| **NT** | *"Além das features óbvias, que feature não-óbvia reflete o mecanismo do processo? Essa combinação de variáveis faz sentido físico ou é apenas ruído correlacionado?"* |
| **Bloom: Aplicar** | Cada equipe treina o **baseline** (regressão linear, Random Forest simples ou regressão média) com validação e documenta a métrica (RMSE/MAE) em uma célula de texto |
| **Sequencial** | Pipeline de etapas em células numeradas: limpar → EDA → features → baseline → avaliar → documentar |
| **SJ** | **Checklist:** [ ] lags/médias móveis criadas, [ ] features com justificativa escrita, [ ] baseline treinado, [ ] RMSE/MAE documentado, [ ] pipeline replicável |
| **NT** | Na mentoria: propor 1 arquitetura/teste alternativo ao baseline e 1 pergunta de causalidade para a equipe responder na próxima aula |

**Rubrica/entrega esperada (substitui gabarito numérico):**

| Critério | Atingiu | Parcial | Não atingiu |
|---|---|---|---|
| Dados limpos e verificados | Nulos/outliers tratados com justificativa | Tratados sem justificativa | Não tratados |
| EDA final com gráficos | 3+ gráficos + 1 página de insights | Gráficos sem insights | Ausente |
| Features criadas | 2+ features com justificativa física | Criadas sem justificativa | Ausente |
| Baseline treinado | Rodando com métrica documentada | Rodando sem métrica | Não roda |
| Entregável | Notebook completo/Aula 26 | Parcial | Ausente |

**Roteiro do professor:**

1. **Mentoria individual (15 min/equipe)** na ordem definida: revisar checklist, desbloquear travamentos, corrigir abordagem, definir próximo passo
2. Enquanto uma equipe é atendida, manter as demais em fluxo com apoio vindo da mesa
3. Propor a 1 teste alternativo (arquitetura/feature) por equipe — verificarão na próxima aula
4. Encorajar a **documentação da métrica do baseline**: o número importa como ponto de partida medível
5. Registrar o resultado da mentoria (bloqueio resolvido, pendência, próximo passo) em formulário rápido
6. Sinalizar equipes em risco de ficar para trás e dar atenção extra

---

### 4. Discussão (15 min) — Checkpoint das Equipes

| Aspecto | Atividade |
|---|---|
| **Bloom: Avaliar** | Cada equipe apresenta em **1-2 min**: o que foi concluído, a maior dificuldade, a métrica do baseline e o próximo passo |
| **Verbal** | Cada equipe explica oralmente uma decisão de limpeza/feature que tomou e por quê |
| **Ativo** | Rodada rápida de apresentações com feedback construtivo do professor e da turma |
| **NT** | Pergunta coletiva: *"Equipes com baseline ruim — por que isso é informação valiosa e não fracasso? O que o baseline 'ruim' já está dizendo sobre o problema?"* |
| **Reflexivo** | 2 min de escrita individual/em equipe: "Que 1 feature ainda não tentei e por que ela poderia ajudar?" |

**Roteiro do professor:**

1. Conduzir a rodada de 1-2 min/equipe (cronometrar) (8 min)
2. Dar feedback construtivo por equipe, destacando boas abordagens para a turma (4 min)
3. Fechar com a pergunta coletiva dos baselines 'ruins' (2 min)
4. Pausa reflexiva escrita de 1 min (1 min)

---

### 5. Fechamento e Tarefa (5 min)

| Aspecto | Atividade |
|---|---|
| **SJ** | Revisar o **próximo passo de cada equipe** e consolidar as entregas para a Aula 26 |
| **Bloom: Aplicar** | Consolidar o notebook do projeto como um documento replicável e versionado |
| **Global** | Conectar o estado atual ao final do Projeto Integrador: *"Daqui para frente melhoramos arquitetura e tuning sobre um baseline que já conhecemos."* |

**Roteiro do professor:**

1. Resumir o estado geral da turma e as pendências coletivas (2 min)
2. Reforçar a tarefa e o prazo (2 min)
3. Preview da Aula 26: "Na próxima aula vamos evoluir o baseline para a arquitetura final do projeto." (1 min)

**Tarefa pós-aula (Bloom: Criar):**

> Cada equipe entrega, antes da Aula 26, o notebook atualizado do Projeto Integrador contendo: (1) dados limpos com justificativas; (2) EDA final com gráficos e 1 página de insights; (3) features criadas e documentadas; (4) baseline treinado com RMSE/MAE documentado; (5) o teste alternativo sugerido na mentoria — implementado ou justificadamente adiado.
>
> **Trilha NT:** Implemente o teste alternativo sugerido (arquitetura ou feature) e compare com o baseline. A diferença confirma ou refuta sua hipótese de engenharia?
>
> **Trilha SJ:** Checklist da entrega: [ ] dados limpos, [ ] EDA final, [ ] features documentadas, [ ] baseline treinado, [ ] métrica documentada, [ ] próximo passo definido.

**Entrega:** Link do Google Colab (notebook do projeto, por equipe). Prazo: antes da Aula 26.

**Critérios de avaliação:**

| Critério | Peso |
|---|---|
| Dados limpos com justificativas | 20 % |
| EDA final com gráficos e insights | 20 % |
| Features criadas e documentadas | 15 % |
| Baseline treinado com RMSE/MAE | 25 % |
| Próximo passo definido e justificado | 20 % |
| Bônus NT: desafio extra implementado | +20 % |

---

## Materiais Necessários
- [ ] Slides — meta da oficina, mapa do percurso, checklist de entrega
- [ ] Notebook template do Projeto Integrador (base para todas as equipes)
- [ ] Datasets específicos de cada equipe (limpos e prontos)
- [ ] Checklist de entrega (impresso ou no chat do curso)
- [ ] Formulário rápido de registro da mentoria (bloqueio / pendência / próximo passo)
- [ ] Cronômetro para rodízio da mentoria individual (15 min/equipe)

## Bibliografia / Referências
- Referências
- GÉRON, A. Mãos à Obra: Aprendizado de Máquina com Scikit-Learn & TensorFlow. Alta Books, 2021 — Caps. de tratamento de dados, pipelines e avaliação.
- MCKINNEY, W. Python para Análise de Dados. Novatec — limpeza e EDA com pandas.
- Documentação: Pandas, Scikit-learn


---

## Checklist de Verificação
- [x] Duração total = 100 min
- [x] 5 blocos: Abertura → Trabalho Guiado (limpeza/EDA/features) → Baseline + Mentoria → Discussão → Fechamento e Tarefa
- [x] Matriz Pedagógica completa
- [x] Bloom: Lembrar → Compreender → Aplicar → Analisar → Avaliar → Criar
- [x] Felder-Silverman: 4 dimensões representadas (Ativo/Reflexivo, Sensorial/Intuitivo, Visual/Verbal, Sequencial/Global)
- [x] MBTI: NT (perguntas de causalidade e features não-óbvias) + SJ (checklists e cronograma)
- [x] Rubrica/entrega esperada (no lugar de gabarito numérico)
- [x] Roteiro do professor em cada bloco
- [x] Tarefa pós-aula com trilhas NT/SJ
- [x] Mentoría individual de 15 min/equipe incluída no fluxo
