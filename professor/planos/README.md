# Planos de Aula — fonte versionada

Esta pasta é a **fonte canônica** dos 30 planos de aula da disciplina
*Inteligência Artificial Aplicada à Engenharia Química* (UAEQ/UFCG).
As ferramentas de conferência (`ferramentas/verificar_sincronia.py` e
`ferramentas/compatibilizar_decks.py`) leem daqui por padrão — não é mais
necessário passar `--planos` nem definir `IAI_PLANOS`.

## Origem

- Cópia de `C:\Users\lugos\Documents\IA_aulas\Planos_aula_IA\` (31 `.md`; o
  arquivo extra é um índice, não um plano).
- A bibliografia de cada plano foi **reescrita a partir da tela "Referências"
  do deck publicado** (`slides/*.pptx`), que traz as citações completas
  (periódico, volume, páginas, DOI). Isso fecha o round-trip plano → deck sem
  tocar em nenhum `.pptx`: **27/27 aulas com deck conferem**.

## Convenções que as ferramentas exigem

| Elemento | Formato exigido | Consequência se mudar |
|---|---|---|
| Arquivo | `Plano_Aula_NN_*.md` (`NN` com dois dígitos) | aula não encontrada |
| Roteiro | `### N. <Nome do bloco> (<X> min)` | título da tela gerada muda e o round-trip quebra |
| Nome do bloco | só o nome, sem "—" nem parênteses | tela `Roteiro — X min` sai com nome errado |
| Bibliografia | `## Bibliografia` com um item por referência | tela `Referências` não confere |

Blocos padrão das aulas teóricas (100 min, conforme `professor/ementa.md` §6):
`Abertura (10)`, `Teoria (25)`, `Prática (40)`, `Discussão e fechamento (15)`,
`Tarefa (10)`. Blocos alternativos usados nos labs: `Setup`, `Prática`,
`Discussão e Fechamento` com tempos próprios.

## Estado verificado (11/12/2026)

```
python ferramentas/verificar_sincronia.py
aulas conferidas: 27 | sincronizadas: 27 | divergentes: 0 | avisos: 0
```

- Aulas **08, 10 e 12** não têm deck (são laboratórios) e ficam fora da contagem.
- Última divergência fechada: Aula 01 tinha o roteiro do plano em 4 blocos
  (90 min) contra 5 blocos no deck (100 min) — o plano foi corrigido para
  5 blocos, separando `Discussão (15 min)` de `Fechamento e Colheita (10 min)`.
- **Pendência estrutural medida (decisão do professor):** a soma dos blocos do
  roteiro é 90 min em **18 planos** (02–07, 09, 11, 13–23) e 100 min em 9. Os 90 min
  vêm do roteiro ter apenas 4 blocos (`Discussão e Fechamento` com 15 min) e a
  `Tarefa Pós-Aula` existir só como dever de casa. A ementa prevê 10 min de
  `Tarefa` em classe, o que fecharia 100 min. Fechar isso exige editar 18 planos
  **e regerar 18 `.pptx`** — por isso está parado aguardando decisão.
- **Anomalias de carga (aulas 24–30, material local sem push):** Aula 24 soma
  50 min, Aula 27 soma 55 min, Aula 28 soma 120 min. Conferir contra
  `professor/cronograma.md` antes de publicar.

## Correções factuais aplicadas nesta versão

| Aula | Antes | Agora | Motivo |
|---|---|---|---|
| 01 | `### 4. Discussão e Fechamento (15 min)` | `Discussão (15)` + `Fechamento e Colheita (10)` | roteiro somava 90 min contra 100 do deck |
| 12 | `cstr_hibrido_lab.csv`, `trocador_hibrido_lab.csv`, `cstr_extrapolacao.csv` | `dados/aula11/cstr_hibrido.csv`, `dados/aula11/trocador_hibrido.csv`, `dados/aula11/cstr_hibrido_extrapolacao.csv` | arquivos citados não existem em `dados/`; a Aula 12 usa a base produzida na Aula 11 |
| 13 | `from scipy.signal import lsim` na resolução esperada | linha removida | import morto: o código usa integração de Euler explícita + `MLPRegressor`, como no notebook |
| 19 | `cstr_rendimento.csv` | `dados/aula19/cstr_exotermico_xai.csv` | é o arquivo que o notebook efetivamente lê |

Verificação: os 23 nomes de CSV citados nos 30 planos agora resolvem para
arquivos que existem em `dados/` (antes, 5 não resolviam).

## Pendências conhecidas

- **12 CSVs em `dados/` não são citados por nenhum plano**: `reator_fopdt_openloop.csv`,
  `trocador_U_semanal.csv`, `shadow_test_composicao.csv`, `trocador_e101_24h.csv`,
  `semana1_normal.csv` … `semana4_drift.csv` e `variante_A_NaN_rajadas.csv` …
  `variante_D_drift_sensor.csv`. Os dois últimos grupos são **material de exercício**
  (a Aula 04 pede que o aluno troque `semanaX_YYY.csv` pelo seu período; a Aula 02
  usa as variantes como casos de teste) — uso legítimo, sem citação literal.
- **Duas cópias**: a pasta `Planos_aula_IA` fora do repositório continua intacta.
  Toda edição nova deve ser feita **aqui**, senão as cópias divergem de novo.
- **`professor/cronograma.md`** ainda descreve 30 encontros com datas de calendário;
  ao mudar o roteiro de uma aula, conferir a linha correspondente do cronograma.

## Uso

```bash
# conferir sincronia (é o que o hook de pre-push roda)
python ferramentas/verificar_sincronia.py

# regenerar a tela "Roteiro" e a "Referências" de uma aula a partir do plano
python ferramentas/compatibilizar_decks.py --aula 12

# regenerar todas (sobrescreve os .pptx em slides/)
python ferramentas/compatibilizar_decks.py --todas

# instalar o hook de pre-push
bash ferramentas/instalar-hook.sh
```
