# Plano de Aula: Gêmeos Digitais, IIoT e IA Generativa — 100 min

**Disciplina:** Inteligência Artificial Aplicada à Engenharia Química  
**Tema:** Arquitetura de gêmeos digitais (digital twins) de processos químicos — integração de sensores IIoT (OPC-UA, MQTT), computação edge/nuvem, modelos ML/híbridos e IA generativa (LLMs) como assistentes técnicos, com validação por detecção de drift  
**Objetivo Geral:** Capacitar o aluno a projetar conceitualmente um gêmeo digital de um processo químico (trocador de calor ou reator) — desenhando a arquitetura sensores → edge → nuvem → modelo, escolhendo protocolos IIoT, definindo critérios de validação por drift e usando LLMs como assistentes de diagnóstico e documentação de engenharia.

---

## Matriz Pedagógica

| Pilar | Abordagens nesta aula |
|---|---|
| **Bloom** | Lembrar → Compreender → Aplicar → Analisar → Avaliar → **Criar** |
| **Felder-Silverman** | Ativo (desenhar arquitetura de DT e escrever/avaliar prompts de LLM em equipe) / Reflexivo (pausa: "se o twin diverge da planta real por 6%, quem está errado: o sensor, o modelo ou a planta?"); Sensorial (casos reais — Shell, Siemens, Petrobras; sensores 4–20 mA, protocolos concretos) / Intuitivo (twin como modelo + dados em tempo real + loop de atualização contínua; conceito de drift); Visual (diagrama completo sensores → edge → nuvem → modelo → atuador; curva de drift) / Verbal (explicação de OPC-UA vs MQTT, do que é um twin "vivo"); Sequencial (sensores → aquisição → edge → nuvem → modelo → validação → decisão) / Global (DT como a integração final de tudo do curso — EDA, ML, híbrido, LSTM, otimização, controle — rumo à planta autônoma) |
| **MBTI** | NT (critérios quantitativos para decidir quando o twin deixou de representar a planta — limiar de drift, incerteza do modelo, trade-off fidelidade × custo de retreino) + SJ (checklist metodológico: componentes do DT, fontes de dados, protocolos, frequência de atualização, plano de validação) |

---

## Desenvolvimento (100 min)

### 1. Abertura (10 min) — O Espelho Digital da Planta

| Aspecto | Atividade |
|---|---|
| **Bloom: Lembrar** | "E se você pudesse testar qualquer modificação na planta sem arriscar nada? E se o modelo 'aprendesse' continuamente com dados novos?" — eliciar conceitos já vistos: modelo preditivo, retreino, simulação |
| **Sensorial** | Caso real: Shell reduziu paradas não programadas em ~40% usando gêmeo digital de refinaria. Implantação ≈ R$ 2 M; economia anual ≈ R$ 5 M; payback ≈ 5 meses. Outro: Siemens usa DT de gás de turbinas para manutenção preditiva |
| **Global** | **Mapa conceitual**: Tudo que aprendemos (EDA, ML, híbrido, LSTM, otimização, controle, SHAP) → **Gêmeo Digital** → Planta autônoma e auto-otimizável. Este é o "projeto final" conceitual do curso |
| **SJ** | **Cronograma** projetado: 0-10 min → Abertura; 10-35 min → Teoria; 35-75 min → Prática; 75-90 min → Discussão; 90-100 min → Fechamento + tarefa |
| **NT** | **Pergunta desafio**: *"Um twin não é uma cópia perfeita — é um modelo que se atualiza com dados em tempo real. Se a planta e o twin discordam por mais de 5% por mais de 1 h, quem está errado: o sensor, o modelo ou a planta? Como decidir se o twin precisa ser retreinado?"* |

**Roteiro do professor:**

1. Recall da jornada do curso — "o que já sabemos fazer com dados e modelos?" (2 min)
2. Casos reais (Shell, Siemens) — motivação com números concretos (3 min)
3. Mapa conceitual: modelos + dados em tempo real + loop de atualização = Gêmeo Digital (2 min)
4. Cronograma + pergunta desafio NT (3 min)

---

### 2. Teoria (25 min) — Arquitetura de um Gêmeo Digital

| Aspecto | Atividade |
|---|---|
| **Bloom: Compreender** | Analogia: *"Um gêmeo digital é como um simulador de voo que recebe os dados do avião real em tempo real — se o simulador usa dados antigos, ele para de representar o voo real. O twin vivo é o simulador que aprende com cada novo dado."* |
| **Intuitivo** | Dedução dos 4 pilares do DT: |
| | **(1) Modelo** (ML/híbrido/primeiros princípios) que representa o processo; |
| | **(2) Dados em tempo real** via IIoT (medições contínuas de campo); |
| | **(3) Loop de atualização contínua** (retreino periódico para reajustar o modelo aos dados novos); |
| | **(4) Capacidade de simulação** ("o que acontece se eu aumentar T em 5 °C?") |
| **Verbal** | Explicação dos protocolos e camadas: |
| | **OPC-UA** — protocolo padrão industrial, seguro e interoperável, usado por ~80% das plantas (plc, histórico, tag de variável). |
| | **MQTT** — leve, publish/subscribe, ideal para sensores simples e redes de baixa largura de banda. |
| | **Edge** — processamento/inferência local (PLC moderno); **Cloud** — treinamento pesado + dashboard + histórico. |
| **Sensorial** | Mostrar *hardware*/números reais: sensor 4–20 mA, taxa de amostragem (1 s a 1 min), latência edge (~ms) vs cloud (~s) |
| **Visual** | **Três diagramas nos slides:** (1) Arquitetura completa: sensores → PLC/RTU → OPC-UA → edge server (limpeza + inferência rápida) → cloud (DT completo + dashboard) → atuadores (via OPC-UA); (2) Comparação OPC-UA vs MQTT em tabela; (3) Curva de drift: erro predição vs tempo, com limiar de alerta |
| **Sequencial** | **Pipeline no quadro:** (1) Sensores; (2) Aquisição (OPC-UA/MQTT); (3) Edge (limpeza + inferência); (4) Cloud (treino + twin); (5) Validação por drift; (6) Ação/atuador |

**Fórmula chave — detecção de drift:**

$$
\text{MAE}_{\text{janela}}(t) = \frac{1}{N}\sum_{i=1}^{N} |y_i^{\text{real}} - \hat{y}_i^{\text{twin}}|
\quad \Rightarrow \quad
\text{se } \text{MAE}(t) > \theta \text{ por } \Delta t > \tau \text{ → alerta de retreino}
$$

Onde $\theta$ é o limiar de erro (ex.: 5%) e $\tau$ o tempo de persistência (ex.: 1 h). Essa regra separa *ruído transitório* (aceitável) de *drift persistente* (exige ação).

---

### 3. Prática (40 min)

#### 3.1. Exercício Guiado (20 min) — Bloom: Aplicar — Projeto Conceitual do DT do Trocador

| Aspecto | Atividade |
|---|---|
| **Bloom: Aplicar** | Projetar conceitualmente o DT de um **trocador de calor** (retomando Aula 12/17): definir sensores, modelo, frequência e validação |
| **Ativo** | Em duplas, preencher o template: sensores → modelo → frequência → dashboard → alerta |
| **Reflexivo (2 min)** | Pausa: "Por que a frequência de atualização de 1 min faz sentido aqui? E se o drift só aparecer após 2 h de incrustação gradual?" |
| **Sequencial** | Seguir o pipeline de 7 campos do diagrama (sensores, aquisição, edge, cloud, modelo, validação, ação) |
| **Sensorial** | Usar grandezas físicas do trocador: T_entrada, T_saída, vazão, ΔP — e modelo híbrido (U estimado por ML + balanço de energia) |

**Enunciado:**

> Projete conceitualmente o gêmeo digital do trocador E-101 (referência das Aulas 12 e 17). Complete o diagrama e justifique cada escolha:
>
> 1. **Sensores** — liste as variáveis medidas (T_entrada, T_saída, vazão, ΔP) e os protocolos de aquisição (OPC-UA MQTT)
> 2. **Modelo** — escolha o modelo do twin: híbrido (U estimado por ML + balanço de energia) ou apenas ML. Justifique
> 3. **Frequência** — frequência de atualização do retreino (1 min) e justificativa
> 4. **Dashboard** — T_saída real vs T_saída do twin, U estimado, alerta de incrustação
> 5. **Validação** — limiar de drift (erro > 5% por > 1 h) e a ação disparada (alerta de incrustação / retreino)

**Gabarito numérico:** Twin com U estimado: instalação limpa U ≈ 800 W/m²K (limite de projeto); após incrustação gradual, U cai para ≈ 400 W/m²K. Limiar de alerta em MAE(T_saída) > 5% por > 1 h — o drift de incrustação evolui em horas, então 1 h é suficiente para separar ruído de tendência. Resposta-tipo: usar MQTT para sensores simples + OPC-UA para o PLC; modelo híbrido preferível (preserva física + aprendizado do U); retreino de 1 min via edge/cloud.

#### 3.2. Exercício em Grupo (20 min) — Bloom: Analisar — Comparação de Equipamentos + LLM

| Aspecto | Atividade |
|---|---|
| **Bloom: Analisar** | Cada grupo analisa um equipamento diferente (reator, coluna, bomba, compressor) e compara com o trocador — quais sensores mudam? Qual o drift mais provável? |
| **Ativo** | 4 grupos, 4 equipamentos. Projetar o DT em ~10 min e apresentar em 2 min por grupo |
| **Demonstração LLM** | Usar API para gerar um relatório a partir dos dados do DT. Prompt: *"Com base nos dados de 24 h do trocador E-101, escreva um parágrafo diagnosticando a condição operacional."* A turma avalia: alucinou? Correto? Útil? |
| **NT** | "Como um LLM pode detectar drift que o limiar de MAE não pega? O que diferencia um 'ótimo' retreino de um retreino por ruído?" |
| **SJ** | **Checklist do projeto de DT:** [ ] sensores listados, [ ] protocolos definidos, [ ] modelo escolhido, [ ] frequência definida, [ ] validação/drift definida, [ ] sempre que LLM for usado, há revisão humana (controle de alucinação) |

---

### 4. Discussão (15 min)

| Tempo | Atividade |
|---|---|
| 5 min | **Ativo:** Cada grupo apresenta seu DT (reator, coluna, bomba, compressor) — principais sensores e drift esperado |
| 5 min | **Bloom: Avaliar:** "O twin é confiável para decidir? Se o MAE ficar em 6% por 3 h, devo parar a planta, retreinar ou apenas supervisionar? Como equilibrar falso alarme e alarme perdido?" (resposta: ajustar θ e τ, validar com manutenção programada) |
| 5 min | **Reflexivo:** "Escreva **1 risco** de usar LLM como assistente técnico em planta real (ex.: alucinação, dados confidenciais em API pública)" |

### 5. Fechamento e Tarefa (10 min)

| Tempo | Atividade |
|---|---|
| 3 min | **Síntese:** o professor retoma em 3 pontos no quadro — o que a aula provou · o que ela **não** prova · o que fica em aberto — fechando o objetivo declarado: *"Capacitar o aluno a projetar conceitualmente um gêmeo digital de um processo químico (trocador de calor ou reator) — desenhando a arquitetura sensores → edge →..."* |
| 3 min | **Disparo da Tarefa Pós-Aula:** leitura do enunciado e da rubrica, prazo explícito (**Antes da Aula 22 (7 dias)**) e dúvidas de interpretação resolvidas em sala, não por e-mail |
| 2 min | **Preview da Aula 21:** "Na próxima aula vamos unir tudo: controle preditivo (MPC) rodando sobre o gêmeo digital — o twin deixa de ser observador e passa a conduzir a planta." |
| 2 min | **Ticket de saída:** cada aluno entrega, em 1 frase, sua resposta à pergunta-desafio da aula — porta de saída que o professor lê antes da próxima aula |

---

### 6. Tarefa Pós-Aula (Bloom: Criar)

**Enunciado:**

> Produza um **documento de 1 página** propondo um gêmeo digital para um processo de sua escolha (reator CSTR da Aula 5, coluna de destilação da Aula 8, trocador E-101 da Aula 12/17, etc.). Inclua:
>
> - **Diagrama** da arquitetura: sensores → edge → nuvem → modelo → ação
> - **Sensores** — grandezas, range e protocolo (OPC-UA / MQTT)
> - **Modelo** do twin (ML / híbrido / primeiros princípios) e justificativa
> - **Frequência** de atualização e retreino
> - **Benefício estimado** (redução de parada, energia, manutenção)
> - **Validação** — limiar de drift (θ e τ) e o que dispara a ação
>
> **Trilha NT:** Inclua uma seção "Validação do Twin" com análise quantitativa: defina θ e τ com justificativa (erro de predição > 5% por > 1 h → alerta de retreino) e discuta o trade-off falso alarme × alarme perdido.
>
> **Trilha SJ:** Inclua um checklist de implantação: [ ] sensores, [ ] protocolo, [ ] modelo, [ ] frequência, [ ] validação, [ ] revisão humana do uso de LLM, [ ] conclusão.

**Entrega:** Documento em PDF/Markdown (1 página). Prazo: Antes da Aula 22 (7 dias).

**Critérios de avaliação:**

| Critério | Peso |
|---|---|
| Diagrama de arquitetura completo | 20 % |
| Sensores com range e protocolo | 15 % |
| Modelo do twin com justificativa | 20 % |
| Frequência de atualização/retreino + validação de drift | 25 % |
| Benefício estimado com lógica | 20 % |
| Bônus NT: desafio extra implementado | +20 % |

---

## Materiais Necessários
- [ ] Slides — arquitetura do DT, OPC-UA vs MQTT, curva de drift, casos Shell/Siemens
- [ ] Template de projeto de DT (diagrama de blocos em 7 campos)
- [ ] Exemplo de relatório gerado por LLM (pré-generado) para a avaliação crítica
- [ ] Acesso à API de um LLM (ex.: OpenAI/Claude) para a demonstração — com credenciais locais
- [ ] Dados de exemplo do trocador E-101 (24 h) para o exercício guiado

## Bibliografia / Referências
- Referências
- GÉRON, A. Mãos à Obra: Aprendizado de Máquina com Scikit-Learn, Keras e TensorFlow. Alta Books, 2021
- KRITZINGER, W.; KARNER, M.; TRAAR, G.; HENJES, T.; SIHN, W. Digital Twin in manufacturing: a categorical literature review and classification. IFAC-PapersOnLine, v. 51, n. 11, p. 1016–1022, 2018. — taxonomia modelo digital / sombra digital / gêmeo digital, conforme o sentido do fluxo automático de dados
- ISO 23247-1:2021. Automation systems and integration — Digital twin framework for manufacturing — Part 1: Overview and general principles. Genebra: ISO, 2021. (a série inclui ainda as Partes 2 — arquitetura de referência, 3 — representação digital dos elementos, 4 — troca de informações)
- ISO 23247-2:2021. Automation systems and integration — Digital twin framework for manufacturing — Part 2: Reference architecture. Genebra: ISO, 2021. — quatro domínios: elemento observável, comunicação de dispositivos, gêmeo digital e usuário
- Digital Twin Consortium. Capabilities Periodic Table. 2021. — framework setorial de capacidades de gêmeos digitais
- OPC Foundation — OPC-UA
- MQTT — MQTT.org
- SHELL CATALYSTS & TECHNOLOGIES. Digital solutions to advance the energy transition — relatório setorial com o caso do gêmeo digital da refinaria de Pulau Bukom.


---

## Checklist de Verificação
- [x] Duração total = 100 min
- [x] 5 blocos: Abertura → Teoria → Prática → Discussão → Fechamento (+ Tarefa)
- [x] Bloom: Lembrar → Compreender → Aplicar → Analisar → Avaliar → Criar
- [x] Felder-Silverman: 4 dimensões (Ativo/Reflexivo, Sensorial/Intuitivo, Visual/Verbal, Sequencial/Global) representadas
- [x] MBTI: NT (critérios de drift, trade-off quantitativo) + SJ (checklist)
- [x] Prática: 3.1 Exercício Guiado (Aplicar) + 3.2 Exercício em Grupo (Analisar)
- [x] Gabarito numérico fornecido (U ≈ 800 → 400 W/m²K por incrustação; limiar MAE > 5% por > 1 h)
- [x] Roteiro do professor em todos os blocos
- [x] Tarefa pós-aula com trilhas NT/SJ
- [x] Detecção de drift (θ, τ) e validação do twin
- [x] LLMs como assistentes técnicos, com controle de alucinação
