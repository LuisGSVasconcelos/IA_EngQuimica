# Fatos verificados e números aprovados

Toda afirmação numérica sobre o mundo que aparece em slide, notebook ou plano precisa
estar nesta lista — com a fonte. O que não está aqui não entra: ou se comprova, ou se
declara como "ordem de grandeza para discussão", ou se remove.

`ferramentas/verificar_sincronia.py` lista automaticamente todo percentual que aparece
perto de nome de empresa. Se o número for legítimo, registre-o abaixo; se não, corrija
o material.

## Casos industriais

| Afirmação | Onde | Fonte | Situação |
|---|---|---|---|
| Shell monitora mais de 10.000 equipamentos com modelos por ativo | aula 20, slide 2 | Shell / C3 AI, material de caso (2019–2022) | verificado |
| Gêmeo digital da válvula de controle em Pernis: avisos de 4 a 75 dias antes da falha | aula 20, slide 2 | idem | verificado |
| Duas paradas evitadas nas duas primeiras semanas ≈ US$ 2 M | aula 20, slide 2 | idem | verificado |
| Siemens usa gêmeo digital de turbinas a gás para manutenção preditiva | aula 20, slide 2 | material institucional Siemens | verificado (qualitativo) |

## Normas e padrões

| Afirmação | Onde | Fonte | Situação |
|---|---|---|---|
| OPC-UA é padronizado pela série IEC 62541 | aula 20, slide 5 | ISO/IEC 62541 | verificado |
| ISO 23247 define a arquitetura de referência de gêmeos digitais | aula 20 | ISO 23247-1/-2:2021 | verificado |

## Números de exercício (ordem de grandeza declarada, não fato)

| Item | Valor usado | Onde | Observação |
|---|---|---|---|
| Cromatógrafo em linha | R$ 200 mil + R$ 30 mil/ano | aula 07 | ordem de grandeza para a conta de payback |
| Soft-sensor equivalente | R$ 50 mil + R$ 5 mil/ano | aula 07 | idem |
| Cenário de ROI de implantação | 0,1 % / 0,25 % / 0,8 % do faturamento | aula 21, slide 7 | cenário hipotético do exercício (pessimista / realista / otimista) |

## Removidos por falta de fonte

| O que era | Onde | Por quê |
|---|---|---|
| "Shell reduziu paradas em ~40 %; R$ 2 M de implantação; R$ 5 M/ano; payback 5 meses" | aula 20, slide 2 | conjunto não reproduzível; substituído pelos fatos acima |
| "OPC-UA usado por ~80 % das plantas" | aula 20, slide 5 | não há pesquisa que sustente; substituído pela norma |
| "Vagas com Python + ML cresceram ~300 % em 5 anos (LinkedIn 2024)" | aula 23, slide 2 | não rastreável até o relatório citado |
| "Salário com competência de IA ≈ 40 % maior (Glassdoor 2024)" | aula 23, slide 2 | idem |
| "XGBoost ganha 90 % dos campeonatos Kaggle" | aula 05 | o artigo de Chen & Guestrin (2016) não afirma isso |

## Como citar os números de mercado (aula 23)

Não exibir percentual de memória. Abrir a edição vigente do *Future of Jobs Report* (WEF)
e citar o número dela, com o ano. Para faixa salarial, consultar o Glassdoor na data da
aula. O slide 2 foi reescrito para pedir exatamente isso.
