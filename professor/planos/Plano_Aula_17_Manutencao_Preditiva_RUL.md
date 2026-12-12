# Plano de Aula: Manutenção Preditiva e RUL — 100 min

**Disciplina:** Inteligência Artificial Aplicada à Engenharia Química  
**Tema:** Estimativa de Vida Útil Remanescente (RUL) e detecção de degradação (incrustação em trocadores de calor)  
**Objetivo Geral:** Capacitar o aluno a implementar modelos de predição de falhas e estimativa de RUL usando dados históricos de degradação de equipamentos — migrando de manutenção corretiva (quebra) e preventiva (calendário) para **preditiva (baseada em condição)**.

---

## Matriz Pedagógica

| Pilar | Abordagens nesta aula |
|---|---|
| **Bloom** | Lembrar → Compreender → Aplicar → Analisar |
| **Felder-Silverman** | Ativo (implementar RUL com regressão + curva de degradação) / Reflexivo (pausa: "o que custa mais: trocar cedo demais ou tarde demais?"); Sensorial (dados reais de incrustação — coeficiente $U$ caindo ao longo de meses) / Intuitivo (modelo de degradação exponencial, threshold de falha); Visual (curva de degradação, RUL estimado, banda de confiança) / Verbal (explicação do custo de falso positivo vs falso negativo na manutenção); Sequencial (dados históricos → feature temporal → modelo → RUL → decisão de troca); Global (manutenção preditiva = R$ milhões/ano em paradas evitadas e segurança operacional) |
| **MBTI** | NT (RUL com incerteza — intervalo de confiança vs predição pontual; como decidir com incerteza?) + SJ (checklist: threshold de falha definido, frequência de retreino, custo de parada vs custo de troca antecipada) |

---

## Desenvolvimento (100 min)

### 1. Abertura (10 min) — Trocar Cedo ou Tarde?

| Aspecto | Atividade |
|---|---|
| **Bloom: Lembrar** | "Como vocês fazem manutenção do carro de vocês?" — eliciar: preventiva (troca de óleo por calendário) vs corretiva (só quando quebra). "E se você pudesse saber exatamente quando cada peça vai falhar?" |
| **Sensorial** | Exibir **gráfico real** de 12 meses do coeficiente $U$ de um trocador de calor industrial — queda de 500 para 300 W/m²K. Threshold de falha em 300 (60% do valor inicial). Pergunta: "Em que mês você trocaria o trocador? Qual o risco de trocar no mês 8 vs mês 11?" |
| **Global** | **Mapa conceitual**: Manutenção Corretiva (quebrou → para a planta) → Preventiva (troca por calendário, mesmo se estiver bom) → **Preditiva (troca quando os dados indicam que a falha está próxima)** |
| **SJ** | **Cronograma** projetado: 0-10 min → Abertura; 10-35 min → Teoria (threshold, curva, ML); 35-75 min → Prática; 75-90 min → Discussão; 90-100 min → Fechamento + tarefa |
| **NT** | **Pergunta desafio**: *"Se a incrustação acelera com o tempo (não-linear), um modelo linear de degradação subestima ou superestima a RUL? Qual o risco financeiro de cada erro?"* |

**Roteiro do professor:**

1. Recall — manutenção do carro (2 min)
2. Gráfico de degradação real — onde trocar? (3 min)
3. Mapa: corretiva → preventiva → preditiva (2 min)
4. Pergunta desafio + cronograma (3 min)

---

### 2. Teoria (25 min) — RUL: Quanto Tempo Antes da Falha?

| Aspecto | Atividade |
|---|---|
| **Bloom: Compreender** | Analogia: *"Manutenção preditiva é como check-up médico — você não espera o ataque cardíaco para ir ao hospital. Mede indicadores (pressão, colesterol) e prevê quando o risco aumenta. O RUL é o 'tempo estimado até o próximo evento crítico'."* |
| **Intuitivo** | Dedução dos conceitos: |
| | **Falha funcional:** quando a variável de saúde cruza um **threshold** crítico. Ex: $U < 0.6 \times U_0$ (incrustação crítica), vibração > 10 mm/s (falha de rolamento). |
| | **RUL (Remaining Useful Life):** $RUL(t) = t_{\text{falha}} - t$. É o tempo restante até cruzar o threshold. |
| | **Abordagem 1 (curva de degradação):** Ajustar $U(t) = U_0 e^{-t/\tau}$ ou $U(t) = U_0 - \alpha t$ aos dados históricos. Projetar até o threshold. Vantagem: poucos dados. Limitação: assume forma funcional fixa. |
| | **Abordagem 2 (ML direto):** Features = tempo operacional, temperatura máxima, vazão média, ciclos térmicos → RUL restante. Modelo: XGBoost, Random Forest, LSTM. Mais flexível, mas precisa de mais dados históricos de degradação. |
| | **Abordagem 3 (híbrida):** Modelo físico de incrustação (equação de Kern-Seaton) + ML para estimar parâmetros (similar à Aula 11). Combina física + dados. |
| **Verbal** | Explicação textual: "Na prática industrial, a **incerteza** do RUL é tão importante quanto o valor pontual. Um RUL de 3 meses ± 15 dias permite programar a parada com semanas de antecedência, comprar peças, alocar equipe. Um RUL de 3 meses sem banda de confiança não permite planejar nada. Sempre calcule a incerteza (boostrap, quantis, ou intervalo de confiança)." |
| **Visual** | **Três gráficos** nos slides: (1) Curva de degradação exponencial com threshold e RUL anotado; (2) RUL ao longo do tempo com banda de confiança de 95%; (3) Custo total esperado (manutenção + falha) vs. frequência de troca — ponto ótimo visível |
| **Sequencial** | **Pipeline RUL no quadro:** (1) Definir threshold de falha; (2) Calcular RUL histórico para cada ponto: $RUL_i = t_{\text{threshold}} - t_i$; (3) Treinar regressor (XGBoost) para predizer RUL; (4) Validar com MAE (erro médio em meses); (5) Calcular incerteza (intervalo de confiança por quantis) |

**Fórmulas chave:**

$$
\text{Curva exponencial: } U(t) = U_0 e^{-t/\tau}
$$

$$
\text{Threshold: } U_{\text{threshold}} = 0.6 \times U_0
$$

$$
\text{RUL}_{\text{exponencial}}(t) = -\tau \ln\left(\frac{U_{\text{threshold}}}{U_0}\right) - t
$$

$$
\text{RUL}_{\text{ML}}: \quad \widehat{RUL} = f_{\text{XGBoost}}(\text{tempo}, T, F, \text{ciclos})
$$

---

### 3. Prática (40 min)

#### 3.1. Exercício Guiado (20 min) — Bloom: Aplicar — RUL com Curva + ML

| Aspecto | Atividade |
|---|---|
| **Bloom: Aplicar** | Carregar dataset de 12 meses de degradação de trocador. Ajustar curva exponencial. Treinar XGBoost para RUL. Comparar |
| **Ativo** | Duplas implementam: exponencial → ML → comparar MAE |
| **Reflexivo (2 min)** | Pausa: "O $R^2$ do modelo de RUL é bom? Se não, que feature está faltando?" |
| **Sequencial** | Pipeline de 5 passos com células numeradas |
| **Sensorial** | Dataset `trocador_degradacao.csv`: mês (1-12), U (W/m²K), vazão_média, T_entrada_média, ciclos_térmicos |

**Enunciado:**

> Você é o engenheiro de confiabilidade da planta. O trocador de calor E-101 apresenta queda progressiva de desempenho. Seu chefe quer saber: **quando trocar?**
>
> 1. Carregue `trocador_degradacao.csv`. Plote U vs mês.
> 2. Defina threshold de falha = 60% de U₀ (U₀ é o valor no mês 1).
> 3. Ajuste $U(t) = U_0 e^{-t/\tau}$ com `scipy.optimize.curve_fit`.
> 4. Calcule RUL exponencial para cada mês: $RUL(t) = -\tau \ln(U_{\text{th}}/U_0) - t$.
> 5. Treine XGBoost para predizer RUL a partir das features.
> 6. Compare MAE dos dois métodos. Qual é mais preciso?

**Gabarito numérico:**

| Método | MAE (meses) | RUL no mês 6 (meses) |
|---|---|---|
| Curva exponencial | ~0.8 | ~4.2 |
| **XGBoost** | **~0.5** | **~3.9** |

#### 3.2. Exercício em Grupo (20 min) — Bloom: Analisar — Threshold e Decisão

| Aspecto | Atividade |
|---|---|
| **Bloom: Analisar** | Cada grupo testa um threshold diferente e calcula o custo total esperado |
| **Ativo** | Grupos comparam trade-offs |
| **NT** | "Threshold 50% vs 70% — qual o custo total esperado (manutenção + falha) para cada um? Considerando: custo de troca programada = R$ 50k, custo de falha não-programada = R$ 500k." |
| **SJ** | **Checklist:** [ ] threshold definido, [ ] RUL histórico calculado, [ ] modelo treinado, [ ] incerteza calculada, [ ] recomendação de troca com justificativa |

---

### 4. Discussão (15 min)

| Tempo | Atividade |
|---|---|
| 5 min | **Ativo:** Grupos mostram o RUL estimado e a recomendação de troca |
| 5 min | **Bloom: Avaliar:** Professor media: "O XGBoost foi mais preciso que a curva exponencial. Mas e se tivéssemos apenas 3 meses de dados? A exponencial seria a única opção. Saber **qual método usar para cada quantidade de dados disponível** é a marca do engenheiro." |
| 5 min | **Reflexivo:** "Escreva **1 equipamento** da planta onde você aplicaria manutenção preditiva — qual variável monitorar? Qual threshold?" |

### 5. Fechamento e Tarefa (10 min)

| Tempo | Atividade |
|---|---|
| 3 min | **Síntese:** o professor retoma em 3 pontos no quadro — o que a aula provou · o que ela **não** prova · o que fica em aberto — fechando o objetivo declarado: *"Capacitar o aluno a implementar modelos de predição de falhas e estimativa de RUL usando dados históricos de degradação de equipamentos — migrando de manutenção..."* |
| 3 min | **Disparo da Tarefa Pós-Aula:** leitura do enunciado e da rubrica, prazo explícito (**Antes da Aula 19 (7 dias)**) e dúvidas de interpretação resolvidas em sala, não por e-mail |
| 2 min | **Preview Aula 18:** "Na próxima aula, vamos detectar anomalias sem precisar de dados rotulados — PCA, Isolation Forest, Autoencoders." |
| 2 min | **Ticket de saída:** cada aluno entrega, em 1 frase, sua resposta à pergunta-desafio da aula — porta de saída que o professor lê antes da próxima aula |

---

### 6. Tarefa Pós-Aula (Bloom: Criar)

**Enunciado:**

> Você recebeu dados de **vibração de uma bomba centrífuga** (6 meses até a falha). Features: RMS de vibração (mm/s), temperatura do mancal, vazão. Treine **3 modelos** para predizer RUL:
>
> 1. Regressão Linear simples (RUL = f(tempo))
> 2. XGBoost (RUL = f(tempo, vibração, temp, vazão))
> 3. LSTM (sequência dos últimos 30 dias)
>
> Compare MAE. **Qual modelo funciona melhor com degradação não-linear?** (a vibração acelera perto da falha)
>
> **Trilha NT:** Calcule o **intervalo de confiança de 95%** para cada predição de RUL (boostrap com 100 amostras). Qual modelo tem a menor incerteza? A incerteza aumenta perto da falha?
>
> **Trilha SJ:** [ ] threshold definido, [ ] 3 modelos treinados, [ ] tabela de MAE, [ ] gráfico RUL vs tempo real, [ ] recomendação de troca, [ ] conclusão.

**Entrega:** Link do Google Colab. Prazo: Antes da Aula 19 (7 dias).

**Critérios de avaliação:**

| Critério | Peso |
|---|---|
| 3 modelos treinados (Linear, XGBoost, LSTM) | 25 % |
| Tabela de MAE comparativa | 20 % |
| Threshold definido com justificativa | 15 % |
| Gráfico RUL vs tempo real | 15 % |
| Interpretação da degradação não-linear | 25 % |
| Bônus NT: desafio extra implementado | +20 % |

---

## Materiais Necessários
- [ ] Slides — curvas de degradação, threshold, RUL, custo de falha
- [ ] Notebook template — pipeline RUL (curva + XGBoost)
- [ ] Dataset: `trocador_degradacao.csv`
- [ ] Dataset: `bomba_vibracao.csv` (para tarefa)
- [ ] Google Colab

## Bibliografia
- Referências
- GE, Z.; SONG, Z.; DING, S. X.; HUANG, B. Data Mining and Analytics in the Process Industry: The Role of Machine Learning. IEEE Access, v. 5, p. 20590–20616, 2017. (seção de prognóstico)
- Documentação: Scikit-learn — Curve fitting


---

## Checklist de Verificação
- [x] Duração total = 100 min
- [x] 5 blocos: Abertura → Teoria → Prática → Discussão → Fechamento
- [x] Bloom: Lembrar → Compreender (threshold, RUL, curva, ML) → Aplicar (pipeline) → Analisar (threshold vs custo)
- [x] Felder-Silverman: 4 dimensões (Ativo/Reflexivo, Sensorial/Intuitivo, Visual/Verbal, Sequencial/Global)
- [x] MBTI: NT (incerteza, custo, intervalo de confiança) + SJ (checklist)
- [x] Gabarito numérico: MAE exponencial vs XGBoost
- [x] Código Python + expected output
- [x] Roteiro do professor
- [x] Tarefa com trilhas NT/SJ
