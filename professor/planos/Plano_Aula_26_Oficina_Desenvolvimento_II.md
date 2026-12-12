# Plano de Aula: Oficina de Desenvolvimento II — 100 min

**Disciplina:** Inteligência Artificial Aplicada à Engenharia Química  
**Tema:** Trabalho guiado do Projeto Integrador — treinamento, validação cruzada, diagnóstico de overfitting, refinamento e comparação de arquiteturas do modelo  
**Objetivo Geral:** Prover tempo supervisionado para as equipes treinarem e refinarem seus modelos do Projeto Integrador — com mentoria focada em validação cruzada (k-fold), diagnóstico e correção de overfitting/underfitting, refinamento de hiperparâmetros e comparação justa de arquiteturas contra o baseline da Aula 25.

---

## Matriz Pedagógica

| Pilar | Abordagens nesta aula |
|---|---|
| **Bloom** | Aplicar (treinar e validar o modelo do grupo) → Analisar (diagnosticar overfitting via curvas de aprendizado e resíduos) → Avaliar (decidir qual arquitetura mantém) |
| **Felder-Silverman** | Ativo (100% hands-on: treinar, validar, refinar em duplas/equipes) / Reflexivo (pausa: "meu modelo aprendeu o padrão ou decorou os dados? como saber?"); Sensorial (dados reais do dataset do projeto, métricas concretas: RMSE, MAE) / Intuitivo (regularização, bias-variance, curvas de aprendizado); Visual (predicted vs real, gráfico de resíduos, curvas de aprendizado, matriz de correlação) / Verbal (cada grupo verbaliza o diagnóstico do seu modelo em 1 frase); Sequencial (treinar → CV → diagnosticar → refinar → comparar) / Global (entender que "modelo bom = acurado + generaliza para dados não vistos") |
| **MBTI** | NT (pensamento analítico: trade-off bias-variância, por que mais complexidade nem sempre ajuda, comparação estatística de arquiteturas) + SJ (checklist estruturado: CV implementada? diff treino/teste? resíduos plotados? baseline batido? — disciplina e ordem no processo) |

---

## Desenvolvimento (100 min)

### 1. Abertura (10 min) — Bater o Baseline

| Aspecto | Atividade |
|---|---|
| **Bloom: Lembrar/Compreender** | "Na Aula 25 fechamos o baseline. Hoje o objetivo é **bater o baseline** com qualidade e honestidade metodológica: RMSE menor E com generalização comprovada — não apenas menor em treino." |
| **Sensorial** | Recuperar na tela o DICAS/resultados do baseline de referência (RMSE treino/teste da Aula 25) e a estrutura do pipeline padrão de validação (Aula 6): split → CV → métricas → diagnóstico. |
| **Global** | **Mapa conceitual** no quadro: Dados → Split train/test → **Validação cruzada k-fold** → Treino → Diagnóstico (overfit/underfit) → Refino → **Comparação de arquiteturas** → Modelo final |
| **SJ** | **Cronograma** projetado: 0–10 min Abertura; 10–40 min Treinamento + CV; 40–75 min Diagnóstico, Refinamento + Mentoria; 75–88 min Discussão; 88–100 min Fechamento + tarefa |
| **NT** | **Pergunta desafio**: *"Um modelo com RMSE de treino muito baixo e RMSE de teste alto: ele é bom ou ruim? POR QUE o primeiro engana?"* — antecipar o conceito de generalização |

**Roteiro do professor:**

1. Recall do baseline da Aula 25 e do pipeline de validação (3 min)
2. Mapa conceitual: treinar → CV → diagnosticar → refinar → comparar (3 min)
3. Cronograma + pergunta desafio NT (4 min)

---

### 2. Treinamento e Validação Cruzada (30 min) — Bloom: Aplicar

| Aspecto | Atividade |
|---|---|
| **Bloom: Aplicar** | Cada equipe treina seu modelo principal sobre o dataset do Projeto Integrador, já dividido em treino/teste, e implementa **validação cruzada k-fold (k=5)** para estimar a capacidade de generalização. |
| **Ativo** | Duplas/equipes rodam no Colab: `train_test_split` (estratificado quando classificação), definir métrica (RMSE/MAE para regressão; Acurácia/F1 para classificação), `cross_val_score(estimador, X, y, cv=5)`. |
| **Sequencial** | Pipeline numerado com células: (1) carregar dados; (2) split; (3) pipeline de pré-processamento; (4) treinar; (5) `cross_val_score`; (6) registrar RMSE médio ± desvio. |
| **Sensorial** | Reforçar o uso do dataset real de cada projeto (não sintético) e a ordem das operações para evitar **data leakage** (normalizar/testar transformações DENTRO de cada fold via Pipeline do sklearn). |
| **Verbal** | Cada equipe escreve **1 frase** descrevendo "o que o CV me diz sobre meu modelo" — colar nos comentários do notebook. |
| **NT** | "O que significa um `cross_val_score` com **alto desvio padrão** entre folds? E se fold 3 der RMSE 2× maior que os outros?" — discutir robustez vs sorte no split. |
| **SJ** | **Checklist do bloco:** [ ] split treino/teste, [ ] métrica definida, [ ] CV k=5 implementada, [ ] sem data leakage (Pipeline), [ ] RMSE/score médio registrado |

**Roteiro do professor:**

1. Rodada entre as mesas: verificar que cada grupo tem o split e a métrica definidos (5 min)
2. Apoiar na implementação do `cross_val_score` com `Pipeline` (evitar data leakage) (15 min)
3. Minicirculação: corrigir erros comuns — target vazando para features, escala aplicada fora do fold (10 min)

**Rubrica/entrega esperada (bloco):** Notebook com split realizado, CV k=5 executada e RMSE/score médio ± desvio registrado em uma célula de texto. Critério: pipeline sem data leakage comprovado.

---

### 3. Diagnóstico e Refinamento + Mentoria (35 min) — Bloom: Analisar e Avaliar

| Aspecto | Atividade |
|---|---|
| **Bloom: Analisar** | Cada equipe **diagnostica** seu modelo: overfitting (RMSE treino muito menor que RMSE teste/validação), underfitting (ambos altos) ou balanço saudável. Usar curvas de aprendizado e resíduos. |
| **Visual** | Gerar 3 gráficos por equipe: (1) **predicted vs real** (diagonal perfeita); (2) **gráfico de resíduos** (aleatórios = ok; padrão = problema); (3) **curva de aprendizado** (gap treino/cross-validação ao crescer dados). |
| **Intuitivo** | Deduzir as alavancas: **overfit** → reduzir complexidade (menos árvores na RF, penalidade `C` menor na logística/linear), regularizar (Ridge/Lasso), mais dados/aumento; **underfit** → mais complexidade, mais features, outra arquitetura. |
| **Bloom: Avaliar** | Após refinar, **comparar arquiteturas**: baseline (Aula 25) vs modelo principal vs 1ª arquitetura alternativa (ex.: RF vs XGBoost vs MLP). Comparar no MESMO fold/teste; o alvo é superar o baseline com validade. |
| **Ativo** | Equipes implementam refinamento (grid/random search de 2–3 hiperparâmetros) e treinam a 2ª arquitetura se houver tempo. |
| **Reflexivo (3 min)** | Pausa: *"Se eu rodar o modelo até a R² de treino chegar a 0,99, por que o teste piora? Vale a pena trocar de modelo só porque o RMSE caiu 0,01?"* |
| **NT** | Comparar o trade-off bias-variância entre as arquiteturas: qual generaliza melhor no CV, não apenas em treino? Considerar custo de treino/inferência. |
| **SJ** | **Checklist de mentoria:** [ ] curvas de aprendizado plotadas, [ ] resíduos plotados, [ ] diagnóstico nomeado (overfit/underfit/ok), [ ] ação de refino aplicada, [ ] 2ª arquitetura comparada, [ ] baseline superado |

**Roteiro do professor (mentoria ativa):**

1. Circulação monitorada: por mesa, pedir o **diagnóstico em 1 frase** ("meu modelo está overfitting porque...") — corrigir diagnósticos errados (15 min)
2. Ajudar na interpretação das curvas de aprendizado e resíduos (10 min)
3. Orientar escolha de alavanca de refino (regularizar, reduzir complexidade, mais dados) e a comparação justa de arquiteturas no mesmo teste (10 min)

**Rubrica/entrega esperada (bloco):** Diagnóstico escrito + curvas de aprendizado e resíduos gerados + ao menos uma ação de refinamento aplicada com efeito medido no RMSE; comparação baseline vs arquitetura candidata. Critérios: diagnóstico correto, decisão justificada, métricas reportadas no mesmo split.

---

### 4. Discussão (13 min) — Comunitário e Avaliativo

| Tempo | Atividade |
|---|---|
| 5 min | **Ativo:** Cada equipe apresenta (em 30 s) arquitetura, RMSE/score do CV e o diagnóstico + alavanca usada. Projetar um gráfico (curva de aprendizado ou resíduos). |
| 5 min | **Bloom: Avaliar:** Aberto à turma: "Qual grupo teve overfitting? O que fez para corrigir?" — coletar e nomear os padrões comuns (complexidade excessiva, dados insuficientes, leakage). |
| 3 min | **Reflexivo individual:** Cada aluno escreve **1 lição** da oficina ("o erro que mais custou / a descoberta mais útil") e cola no notebook — insumo para o relatório técnico. |

**Roteiro do professor:**

1. Mediar apresentações-relâmpago (5 min)
2. Sintetizar padrões de dificuldade e boas práticas coletadas (5 min)
3. Coletar as reflexões individuais como evidência de aprendizagem (3 min)

---

### 5. Fechamento e Tarefa (12 min) — Bloom: Avaliar/Criar

| Aspecto | Atividade |
|---|---|
| **SJ** | Revisar os **critérios da Etapa 2** do Projeto Integrador (rubrica: pipeline, CV, diagnóstico, comparação, métricas, conclusão) que serão avaliados na entrega. |
| **Bloom: Criar** | Orientar a montagem da **entrega final**: notebook completo + relatório técnico (6–8 páginas) consolidando treino, CV, diagnóstico de overfitting, refinamento e comparação de arquiteturas com o baseline. |
| **NT** | Trilha opcional: justificar estatisticamente a escolha da arquitetura (comparar distribuições de erro; citar trade-off bias-variância interpretado sobre os próprios gráficos). |
| **SJ** | **Checklist de entrega:** [ ] notebook limpo e comentado, [ ] CV k-fold, [ ] preditos vs reais + resíduos, [ ] diagnóstico + refinamento documentados, [ ] comparação baseline vs final, [ ] conclusão com métricas |

**Roteiro do professor:**

1. Revisar rubrica/critérios da Etapa 2 explicitamente (4 min)
2. Definir escopo e formato do relatório técnico (4 min)
3. Tirar dúvidas finais e fixar prazo (4 min)

**Tarefa pós-aula (Bloom: Criar):**

> Completar o Notebook do Projeto Integrador com: treinamento do modelo final, validação cruzada k=5, diagnóstico de overfitting (curvas de aprendizado + resíduos), ao menos uma ação de refinamento e comparação com o baseline da Aula 25. Redigir o relatório técnico (6–8 páginas) reportando métricas no mesmo split.
>
> **Trilha NT:** Acrescente uma seção justificando a comparação entre arquiteturas (trade-off bias-variância, custo de treino, estabilidade do CV).
>
> **Trilha SJ:** Use o checklist de entrega (CV, preditos vs reais, resíduos, diagnóstico, comparação, conclusão) para auto-avaliar antes de submeter.

**Entrega:** Notebook do Colab (compartilhado) + relatório técnico PDF/site. Prazo: Aula 27.

**Critérios de avaliação:**

| Critério | Peso |
|---|---|
| Modelo final treinado | 20 % |
| Validação cruzada k=5 | 20 % |
| Diagnóstico de overfitting (curvas + resíduos) | 20 % |
| Refinamento e comparação com baseline | 20 % |
| Relatório técnico 6-8 páginas com métricas | 20 % |
| Bônus NT: desafio extra implementado | +20 % |

---

## Materiais Necessários
- [ ] Slides — pipeline de validação, curvas de aprendizado, diagnóstico overfit/underfit, comparação de arquiteturas
- [ ] Notebook template da oficina (split, `cross_val_score` com Pipeline, curvas de aprendizado, resíduos)
- [ ] Notebooks/vídeos do baseline da Aula 25 de cada equipe
- [ ] Datasets do Projeto Integrador de cada grupo
- [ ] Acesso ao Google Colab + sklearn (Pipelines, `model_selection`)

## Bibliografia / Referências
- Referências
- GÉRON, A. Mãos à Obra: Aprendizado de Máquina com Scikit-Learn, Keras e TensorFlow. Alta Books, 2021 — Caps 2, 3 (validação cruzada), 4 (bias-variância), 7 (ensemble, RF) e 10 (MLP)
- Documentação: Scikit-learn Model Selection (cross_val_score, learning_curve)
- Documentação: Scikit-learn Learning Curves


---

## Checklist de Verificação
- [x] Duração total = 100 min
- [x] 5 blocos: Abertura → Treinamento e Validação Cruzada → Diagnóstico e Refinamento + Mentoria → Discussão → Fechamento e Tarefa
- [x] Bloom: Lembrar/Compreender → Aplicar → Analisar → Avaliar → Criar
- [x] Felder-Silverman: 4 dimensões representadas (Ativo/Reflexivo, Sensorial/Intuitivo, Visual/Verbal, Sequencial/Global)
- [x] MBTI: NT (trade-off bias-variância, comparação estatística) + SJ (checklists estruturados de verificação)
- [x] Rubrica/entrega esperada (substitui gabarito numérico — aula de oficina sem resposta numérica única)
- [x] Roteiro do professor em cada bloco
- [x] Matriz Pedagógica presente
- [x] Tarefa pós-aula com trilhas NT/SJ
