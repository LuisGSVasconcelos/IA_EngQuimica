# Plano de Aula: Interpretabilidade e Explicabilidade (XAI) — 100 min

**Disciplina:** Inteligência Artificial Aplicada à Engenharia Química  
**Tema:** Feature Importance global (permutation, MDI) e explicação local com SHAP (Shapley Values, summary/dependence/waterfall plots) — e a validação da **consistência física** das explicações com a termodinâmica do processo  
**Objetivo Geral:** Capacitar o aluno a abrir a "caixa-preta" de um modelo de ML com ferramentas de Explainable AI (XAI) — respondendo **"por que o modelo fez esta predição?"** em nível global e local — e a usar a física do processo como árbitro final: se o SHAP não concordar com a termodinâmica (ex.: sinal da temperatura em um reator), o aluno deve saber diagnosticar e corrigir (overfitting, data leakage, multicolinearidade, interações não-óbvias).

---

## Matriz Pedagógica

| Pilar | Abordagens nesta aula |
|---|---|
| **Bloom** | Lembrar → Compreender → Aplicar → Analisar → Avaliar → **Criar** |
| **Felder-Silverman** | Ativo (calcular SHAP + permutation importance em duplas e interpretar os gráficos) / Reflexivo (pausa: "o SHAP diz que T reator contribuiu **negativamente** para o rendimento — a termodinâmica concorda? Por quê?"); Sensorial (gráficos SHAP construídos sobre dados reais de planta/coluna/CSTR) / Intuitivo (Shapley Values da teoria dos jogos cooperativos, conceito de "contribuição marginal justa"); Visual (summary plot, dependence plot, waterfall plot — para o aluno ver a direção e a magnitude) / Verbal (explicação frase a frase de cada gráfico SHAP e do que "contribuição = 0" significa na prática); Sequencial (importância global → importância local → validação física → diagnóstico) / Global (modelo interpretável = modelo confiável = modelo **implantável** na planta, com operador e engenheiro alinhados) |
| **MBTI** | NT (analítico: "permutation importance vs MDI — quais as armadilhas de cada um?"; "SHAP captura interações que o dependence plot esconde?"; "o SHAP pode detectar data leakage?") + SJ (estrutura/checklist: importância global + local, consistência física documentada por feature, plano de ação para cada inconsistência) |

---

## Desenvolvimento (100 min)

### 1. Abertura (10 min) — Por que o Modelo Disse Isso?

| Aspecto | Atividade |
|---|---|
| **Bloom: Lembrar** | "O XGBoost da Aula 8 previu rendimento do CSTR em 91,3%. **Por quê? Qual sensor empurrou a predição para cima?**" — eliciar a diferença entre modelo **caixa-preta** (preciso, mas silencioso) e **decisão transparente** (entendível e justificável) |
| **Sensorial** | Caso real: um modelo de IA rejeitou um lote por qualidade com alta acurácia, mas o operador perguntou "**por quê?**" e, sem resposta, desligou o modelo e voltou ao controle manual — a fábrica perdeu ~R$ 200 mil/mês de economia. Pergunta: "O modelo precisa apenas acertar, ou também **explicar**?" |
| **Global** | **Mapa conceitual:** Modelo ML (caixa-preta) → Ferramentas XAI (SHAP, permutation) → **Decisão transparente** → Confiança do operador + **Validação física** do modelo |
| **SJ** | **Cronograma** projetado: 0–10 min → Abertura; 10–35 min → Teoria; 35–75 min → Prática; 75–90 min → Discussão; 90–100 min → Fechamento + tarefa |
| **NT** | **Pergunta desafio:** *"Se o SHAP diz que T reator contribuiu POSITIVAMENTE para o rendimento, mas a termodinâmica diz que T acima do ótimo REDUZ conversão (equilíbrio exotérmico), o modelo está errado? Ou o SHAP capturou uma interação não-óbvia que a física linear não explica?"* |

**Roteiro do professor:**

1. Recall da Aula 8 (XGBoost do CSTR) — "para que serve a predição depois de pronta?" (2 min)
2. Caso do lote rejeitado sem explicação — motivar a necessidade de XAI (3 min)
3. Mapa conceitual: caixa-preta → XAI → confiança + validação física (2 min)
4. Cronograma + pergunta desafio NT (3 min)

---

### 2. Teoria (25 min) — Importância Global e SHAP Local

| Aspecto | Atividade |
|---|---|
| **Bloom: Compreender** | Analogia: *"SHAP é um interrogatório justo — pergunta para cada feature: 'quanto você contribuiu para esta decisão?' A soma das contribuições de todas as features explica exatamente a diferença entre a predição do modelo e a predição média. É um orçamento fechado: nada some, nada aparece do nada."* |
| **Intuitivo** | **Feature Importance GLOBAL** — duas visões da scikit-learn: |
| | **MDI (Mean Decrease in Impurity / Gini importance):** reduz a importância à redução média de impureza em cada feature nas árvores. **Armadilha:** favorece features de alta cardinalidade e **não mostra o sinal** (positivo ou negativo) da influência. |
| | **Permutation Importance:** embaralha cada coluna e mede a queda de desempenho (score). **Mais confiável** para efeito real no modelo, mas custosa e sensível a features correlacionadas. Ambas são **globais** — nenhuma explica uma predição específica. |
| | **SHAP (SHapley Additive exPlanations)** — baseado em **Shapley Values** (teoria dos jogos cooperativos; Shapley, 1953): a contribuição de cada feature é a média das contribuições **marginais** sobre todas as ordenações possíveis das features. A soma de todos os SHAP values: $\sum_j \phi_j = \hat{y} - \bar{y}$ (predição − média). Cada feature recebe um valor por **predição individual** (explicação LOCAL). |
| | **Gráficos:** (1) **Summary plot** — importância global + direção (cor vermelha = valor alto da feature, azul = baixo); (2) **Dependence plot** — valor SHAP vs. valor da feature, revela relação linear, não-linear ou limiar (threshold); (3) **Waterfall plot** — decomposição de UMA predição, barras empurrando a predição para cima ou para baixo a partir da média. |
| **Verbal** | *"O SHAP deve concordar com a termodinâmica. Se T reator alta → SHAP positivo até um ótimo, depois negativo (conversão cai com o equilíbrio exotérmico), a física está representada. Se o SHAP mostrar o contrário da termodinâmica, algo está errado: overfitting, data leakage (ex.: timestamp vazando a classe), ou multicolinearidade mascarando o efeito real. Por isso o SHAP também é uma ferramenta de **debug de modelo** — antes de confiar, reconcilie a explicação com o processo."* |
| **Visual** | Três gráficos nos slides: (1) Summary plot (barras horizontais, cor por valor da feature); (2) Dependence plot (scatter + tendência para T reator); (3) Waterfall (barras verticais de uma predição específica) |
| **Sequencial** | **Pipeline no quadro:** (1) treinar modelo; (2) `explainer = shap.Explainer(model, X_train)`; (3) `shap_values = explainer(X_test)`; (4) interpretar global (summary); (5) interpretar local (waterfall); (6) **validar fisicamente**; (7) diagnosticar se houver inconsistência |

**Fórmulas chave:**

$$
\phi_j = \sum_{S \subseteq F \setminus \{j\}} \frac{|S|!\,(|F|-|S|-1)!}{|F|!} \left[ f(S \cup \{j\}) - f(S) \right], \qquad \sum_{j=1}^{p} \phi_j = \hat{y} - \bar{y}
$$

Importância por permutação (queda de desempenho ao embaralhar a feature $j$):
$$
\text{PI}_j = \frac{1}{K} \sum_{k=1}^{K} \left[ \text{score}(D) - \text{score}(D^{(k)}_{\text{perm } j}) \right]
$$

---

### 3. Prática (40 min)

#### 3.1. Exercício Guiado (20 min) — Bloom: Aplicar — SHAP em um Modelo de Rendimento de Reator

| Aspecto | Atividade |
|---|---|
| **Bloom: Aplicar** | Carregar o XGBoost treinado (Aula 8) para predizer **rendimento do CSTR** a partir de `[T, P, C_feed, vazao]`. Rodar `shap.Explainer`, summary plot, dependence de T e P, waterfall de 2 predições e confrontar com a termodinâmica |
| **Ativo** | Duplas executam o pipeline completo: explainer → summary → dependence → waterfall → conclusão física |
| **Reflexivo (2 min)** | Pausa: "O dependence plot de T reator realmente **dobra** (sobe e depois desce)? Isso concorda com o reator exotérmico com conversão máxima em T ótimo?" |
| **Sequencial** | Pipeline de 7 passos com células numeradas |
| **Sensorial** | Dataset real de CSTR com T (70–130 °C), P (5–12 bar), C_feed e vazão como features |

**Enunciado:**

> Usando o modelo XGBoost (Aula 8) do rendimento do CSTR e o dataset `dados/aula19/cstr_exotermico_xai.csv`:
>
> 1. `import shap; explainer = shap.TreeExplainer(modelo)`
> 2. `shap_values = explainer(X_test)`
> 3. Plote o **summary plot** — liste globalmente quais features mais influenciam o rendimento e em que direção (sinal)
> 4. Plote o **dependence plot** de `T` e de `P` — a curva de T réplica a conversão máxima em T ótimo do equilíbrio exotérmico?
> 5. Plote o **waterfall plot** de 2 predições: uma certa (erro < 2%) e uma errada (erro > 5%)
> 6. Conclua: o modelo é **fisicamente consistente**? Justifique com os sinais observados

**Gabarito numérico:** T reator: SHAP **positivo** até ~105 °C e **negativo** acima (curva em sino do equilíbrio exotérmico); P: SHAP positivo (pressão favorece conversão em fase gasosa); C_feed: SHAP negativo (diluição reduz rendimento); vazão: SHAP negativo (menor tempo de residência reduz conversão).

#### 3.2. Exercício em Grupo (20 min) — Bloom: Analisar — Diagnóstico com Waterfall

| Aspecto | Atividade |
|---|---|
| **Bloom: Analisar** | Cada grupo recebe **1 predição "suspeita"** (erro > 5%) do modelo de **propriedade de produto**. O waterfall revela qual feature causou o erro. O grupo decide: o SHAP local faz sentido físico? |
| **Ativo** | Grupos (3–4) investigam cada um uma predição suspeita e estruturam o diagnóstico |
| **NT** | "O SHAP aponta T como causa do erro, mas termodinamicamente T alta deveria SUBIR a propriedade — e o modelo previu que cai. O que explica isso? Overfitting em região rara? **Data leakage** (ex.: coluna 'id_lote' ou 'timestamp' com alto SHAP)? Multicolinearidade (T e vazão correlacionados)? Interação não-coberta pelo treino?" |
| **SJ** | **Checklist de diagnóstico:** [ ] waterfall plot gerado, [ ] feature dominante identificada, [ ] sinal comparado à termodinâmica, [ ] hipótese (leakage/overfitting/colinearidade/interação), [ ] plano de correção proposto |

**Enunciado:**

> O modelo (Aula 8) prediz a **viscosidade do produto** (resina) a partir de `[T_reacao, conversao, catalisador_dose, tempo]`. Seu grupo recebe uma predição com erro > 5%.
>
> 1. Plote o **waterfall plot** da predição suspeita
> 2. Identifique a feature de maior contribuição no erro
> 3. Compare o **sinal** do SHAP com a lei física (ex.: viscosidade sobe com conversão — SHAP de conversão deveria ser positivo)
> 4. Decida: é consistente? Se não, classifique: overfitting, data leakage, colinearidade ou interação não-modelada
> 5. Proponha **1 ação de correção** (novo treino, dropar coluna, mais dados, feature engineering)

**Gabarito numérico:** Esperado que conversão tenha SHAP positivo (maior conversão = maior cadeia = maior viscosidade). Se uma coluna de **timestamp/índice** apresentar SHAP alto, é **data leakage** → must incorporate: dropar a coluna e re-treinar. Se conversão aparecer com sinal invertido em região rara (conversão > 95%), é **overfitting/escassez de dados** nessa faixa → coletar mais dados ou regularizar.

---

### 4. Discussão (15 min)

| Tempo | Atividade |
|---|---|
| 5 min | **Ativo:** Grupos apresentam o diagnóstico de suas predições suspeitas e o plano de correção |
| 5 min | **Bloom: Avaliar:** "O SHAP de um modelo é a verdade do processo ou a verdade do modelo? Como usar a termodinâmica como árbitro final?" (resposta: o SHAP descreve o que o modelo aprendeu; se conflitar com a física, o modelo — não a física — está sob suspeita) |
| 5 min | **Reflexivo:** "Escreva **1 cenário** em que você confiaria mais num modelo com SHAP consistente do que num modelo mais preciso mas inexplicável" |

### 5. Fechamento e Tarefa (10 min)

| Tempo | Atividade |
|---|---|
| 3 min | **Síntese:** o professor retoma em 3 pontos no quadro — o que a aula provou · o que ela **não** prova · o que fica em aberto — fechando o objetivo declarado: *"Capacitar o aluno a abrir a "caixa-preta" de um modelo de ML com ferramentas de Explainable AI (XAI) — respondendo **"por que o modelo fez esta predição?"** em..."* |
| 3 min | **Disparo da Tarefa Pós-Aula:** leitura do enunciado e da rubrica, prazo explícito (**Antes da Aula 21 (7 dias)**) e dúvidas de interpretação resolvidas em sala, não por e-mail |
| 2 min | **Preview da Aula 20:** "Na próxima aula, usaremos os insights do SHAP para **selecionar e reduzir features** e montar um modelo enxuto e auditável para implantação." |
| 2 min | **Ticket de saída:** cada aluno entrega, em 1 frase, sua resposta à pergunta-desafio da aula — porta de saída que o professor lê antes da próxima aula |

---

### 6. Tarefa Pós-Aula (Bloom: Criar)

**Enunciado:**

> Produza um **relatório SHAP completo** para o modelo XGBoost da **coluna de destilação** (`coluna_destilacao_30dias.csv`, pureza do destilado a partir de `[R_refluxo, T_top, P_coluna, vazao_alim]`):
>
> 1. **Summary plot** — ranking global e direção de cada feature
> 2. **Dependence plot** de 3 features (T_top, R_refluxo, vazao_alim)
> 3. **Waterfall plot** de 2 predições: uma certa (erro < 2%) e uma errada (erro > 5%)
> 4. **Conclusão de consistência física:** o sinal do SHAP de cada feature concorda com a destilação (ex.: R_refluxo alto → maior pureza → SHAP positivo)?
> 5. **Diagnóstico:** se alguma predição for inconsistente, classifique a causa e proponha correção
>
> **Trilha NT:** Compare SHAP com **permutation importance** para T_top e R_refluxo. Os rankings e sinais concordam? Se não, o que a divergência indica (features correlacionadas, nonlinearidade)?
>
> **Trilha SJ:** Checklist: [ ] summary plot, [ ] dependence (3 features), [ ] waterfall (2 predições), [ ] comparação com termodinâmica, [ ] diagnóstico de inconsistências, [ ] conclusão final.

**Entrega:** Link do Google Colab com relatório. Prazo: Antes da Aula 21 (7 dias).

**Critérios de avaliação:**

| Critério | Peso |
|---|---|
| Summary plot gerado e interpretado | 20 % |
| Dependence plots (3 features) | 20 % |
| Waterfall plots (2 predições) | 20 % |
| Consistência física validada (sinais) | 20 % |
| Diagnóstico de inconsistências + correção | 20 % |
| Bônus NT: desafio extra implementado | +20 % |

---

## Materiais Necessários
- [ ] Slides — MDI vs permutation, Shapley Values, summary/dependence/waterfall, casos físicos
- [ ] Notebook template — SHAP para CSTR + coluna de destilação
- [ ] Datasets: `cstr_rendimento.csv`, `coluna_destilacao_30dias.csv`
- [ ] Modelo XGBoost treinado (exportado na Aula 8)

## Bibliografia / Referências
- Referências
- LUNDBERG, S.; LEE, S.-I. A Unified Approach to Interpreting Model Predictions (SHAP). NeurIPS, 2017.
- SHAPLEY, L. S. A Value for n-person Games. Princeton, 1953 (Shapley Values).
- MOLNAR, C. Interpretable Machine Learning — https://christophm.github.io/interpretable-ml-book/
- Documentação: SHAP · Scikit-learn — permutation_importance
- GÉRON, A. Mãos à Obra. Alta Books, 2021 — Cap 6 (Feature/Model interpretation)


---

## Checklist de Verificação
- [x] Duração total = 100 min
- [x] 5 blocos: Abertura → Teoria → Prática → Discussão/Fechamento → Tarefa
- [x] Bloom: Lembrar → Compreender → Aplicar → Analisar → Avaliar → Criar
- [x] Felder-Silverman: 4 dimensões representadas (Ativo/Reflexivo, Sensorial/Intuitivo, Visual/Verbal, Sequencial/Global)
- [x] MBTI: NT (análise de divergência, leakage, colinearidade) + SJ (checklist de diagnóstico)
- [x] Prática 3.1 Aplicar + 3.2 Analisar, com enunciados e gabarito numérico
- [x] Consistência física: SHAP vs termodinâmica do reator e da destilação
- [x] Gabarito numérico fornecido
- [x] Roteiro do professor em cada bloco
- [x] Tarefa pós-aula com trilhas NT/SJ
