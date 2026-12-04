# Revisão: como o estudo foi conferido

Estudo conduzido por Leandro César, das perguntas e definições à revisão final. A análise foi separada da conferência, em três camadas:

1. **Recálculo à parte.** Os dez números principais foram recalculados do zero em `review/recalculate.py`, um script escrito só a partir das definições em palavras, sem reaproveitar o código de `analysis/` e sem consultar as tabelas de resultados nem o perfil da base. Chegou aos mesmos valores (detalhe abaixo).
2. **Leitura adversarial.** Depois do relatório, uma leitura feita para tentar derrubar as conclusões recalculou números nos parquets (`review/adversarial/`) e apontou 19 problemas. Ela derrubou a faixa proposta antes para a taxa em valor (6,9% a 12,4%), e o texto foi corrigido para a leitura atual (6,6% a 7,2% com cortes de valor extremo, 12,4% sem corte ao lado). Registro completo em `docs/leitura-adversarial.md`.
3. **Reexecução.** O estudo foi reexecutado do zero, da extração dos zips às figuras, e as tabelas saíram iguais (ver "Reexecuções" no fim).

Não houve revisão externa por pares. As regras de corte (R2 e S1) foram definidas depois de olhar os dados e não são pré-registro (`docs/definicoes.md`, Emenda 3).

# Recálculo à parte de dez números

- Início: 2026-11-18 16:42:03 · Fim do cálculo: 2026-11-18 16:42:47 (relatório escrito em seguida)
- Script: `review/recalculate.py` (DuckDB 1.5.2, memory_limit 8GB, 8 threads, temporários apagados no fim). Resultados: `review/recalculated_numbers.csv`.
- O recálculo não leu `analysis/`, as tabelas de resultados, a marcação `flags_evento.parquet` nem o perfil da base.

## Método (implementação das definições em palavras)

- R2 = IDs distintos do DET com algum item `VL_ITEM_EVENTO_PAGO > 0` e `informado/pago BETWEEN 999 AND 1001`. Marcados no CONS por `ID IN r2`.
- Principal = CONS sem R2. S1 = principal com `VL_EVENTO_INFORMADO < 1.000.000,00`.
- Taxas: valor = Σglosa/Σinformado; número = média de `(glosa>0)`.
- Mediana = `median()` do DuckDB (interpolação contínua, igual a `quantile_cont(0.5)`).
- Painel = principal, `LG_VALOR_PREESTABELECIDO = 0`, `pago + glosa ≥ informado − 1`; semestre por `ANO_MES_EVENTO`.
- ABC: chave (CD_TABELA_REFERENCIA, CD_PROCEDIMENTO); itens de R2 e com informado nulo fora; eventos vinculados por semi-join (`ID IN ...`). Ordem decrescente de valor, desempate por chave; classe A = % acumulado (incluindo a própria chave) ≤ 80%; registra-se também +1 (chave que cruza 80%).

## Os dez números

| # | Item | Valor |
|---|---|---|
| 1 | Bruto: eventos / Σ informado / Σ pago / Σ glosa | 8.004.199 / R$ 593.500.164.637,41 / R$ 89.150.719.653,30 / R$ 457.556.211.170,37 |
| 2 | R2: eventos / Σ informado / Σ glosa | 23.902 / R$ 438.877.971.431,56 / R$ 438.423.926.278,76 |
| 3 | Principal (7.980.297 ev.): taxa valor / número | 0,1237 / 0,4213 |
| 4 | S1 (7.975.313 ev.): taxa valor / número | 0,0692 / 0,4213 |
| 5 | Pago sem glosa: n / média inf / mediana inf / média pago / mediana pago | 3.763.396 / 13.201,88 / 4.396,39 / 8.942,94 / 3.843,87 |
| 6 | Pago com glosa: idem | 3.082.585 / 26.452,82 / 8.620,04 / 17.861,44 / 7.207,71 |
| 7 | Painel, taxa valor 2025-S1 / 2025-S2 | 0,0932 (3.118.970 ev.) / 0,2298 (3.169.937 ev.) |
| 7 | Painel + corte S1, 2025-S1 / 2025-S2 | 0,0878 (3.118.542 ev.) / 0,0724 (3.169.041 ev.) |
| 8 | P99,9 do informado (principal, inf>0) | R$ 588.603,95 |
| 9 | Critério 1: Σ / chaves / classe A (≤80% · com a que cruza) | R$ 84.500.634.593,63 / 36.919 / 125 · 126 |
| 9 | Top 3 | 63\|031 R$ 25.957.880.428,53 (30,72%); 63\|029 R$ 12.640.938.456,85 (14,96%); 00\|TABELA PROPRIA R$ 6.529.458.797,44 (7,73%) |
| 10 | Critério 2: Σ max(d,0) / Σ d líquido / chaves / classe A | R$ 18.657.063.057,13 / R$ 15.784.011.158,23 / 43.176 / 4 · 5 |
| 10 | Top 3 | 63\|031 R$ 9.366.868.141,73 (50,21%); 63\|029 R$ 2.640.343.976,70 (14,15%); 00\|TABELA PROPRIA R$ 1.360.544.558,89 (7,29%) |

Taxas com 6 casas no CSV.

## Checagens de sanidade

1. **ID único no CONS**: 8.004.199 linhas = 8.004.199 IDs distintos, 0 nulos. Semi-joins não duplicam.
2. **DET × CONS por evento** (tolerância R$ 1): todo evento do CONS tem DET e todo ID do DET está no CONS. Σ pago dos itens = pago do evento em 8.004.196 de 8.004.199; Σ informado bate em 7.942.335 (61.864 divergem, 0,77%).
3. **Somas e identidades no CONS**: Σ informado por UF (27 UFs, nenhuma nula) fecha exatamente com o total; sem valores nulos nem glosa negativa; porém 2.091.436 eventos (26%) têm `informado ≠ pago + glosa` (tol. R$ 1), por isso o filtro "fechado" do painel importa.

Observação: R2 concentra 74% do informado bruto e 96% da glosa bruta com 0,3% dos eventos; o salto do painel em 2025-S2 (0,2298) desaparece com o corte S1 (0,0724), indicando eventos ≥ R$ 1 mi remanescentes fora de R2.

## Comparação com as tabelas da análise

Feita em 2026-11-18, comparando `review/recalculated_numbers.csv` com as tabelas de `results/tables/`. O recálculo partiu só das definições em palavras.

| Nº | Número | Recálculo | Análise (tabela) | Divergência |
|---|---|---|---|---|
| 1 | Bruto: eventos; Σ informado; Σ pago; Σ glosa | 8.004.199; 593.500.164.637,41; 89.150.719.653,30; 457.556.211.170,37 | idem (`A_reconciliacao_total.csv`; `q5_cenarios_taxa_glosa.csv`) | zero |
| 2 | R2: eventos; Σ informado; Σ glosa | 23.902; 438.877.971.431,56; 438.423.926.278,76 | 23.902 (`q2`, soma das classes `evento_escala=true`: 85.294.334.911,56 + 353.583.636.520,00 = 438.877.971.431,56; glosa 85.176.741.196,20 + 353.247.185.082,56 = 438.423.926.278,76) | zero |
| 3 | Principal: taxa valor; número | 0,1237; 0,4213 | 0,12373569…; 0,42134935… (`q5`, `B_taxas_glosa.csv`) | zero |
| 4 | S1: taxa valor; número | 0,0692; 0,4213 | 0,06917858…; 0,42130183… (`q5`) | zero |
| 5 | Pago sem glosa: n; média/mediana informado; média/mediana pago | 3.763.396; 13.201,88/4.396,39; 8.942,94/3.843,87 | idem (`B_resumo_executivo.csv`) | zero |
| 6 | Pago com glosa: idem | 3.082.585; 26.452,82/8.620,04; 17.861,44/7.207,71 | idem (`B_resumo_executivo.csv`) | zero |
| 7 | Escopo painel, taxa valor 1º/2º semestre | 0,093195 (3.118.970 ev.) / 0,229823 (3.169.937 ev.) | 0,09319511 / 0,22982329, mesmos nº de eventos (`E_tiss_taxas.csv`) | zero |
| 7b | Escopo painel com corte S1 | 0,087816 / 0,072423 | **não calculado pela análise** | lacuna, não divergência; acrescentado ao E depois desta revisão (ver nota) |
| 8 | P99,9 do informado (principal, informado>0) | 588.603,95 | 588.603,95 (`D_cortes_outliers.csv`) | zero |
| 9 | Critério 1: Σ; nº chaves A; top 3 | 84.500.634.593,63; 125 (126 incluindo a que cruza 80%); 63/031 30,72%, 63/029 14,96%, 00/TABELA PROPRIA 7,73% | 84.500.634.593,63; 125; mesmas 3 chaves e valores (`C_01_classes.csv`, `C_02_top50.csv`) | zero |
| 10 | Critério 2: Σ max(d,0); Σ d; nº chaves A; top 3 | 18.657.063.057,13; 15.784.011.158,23; 4 (5); 63/031 50,21%, 63/029 14,15%, 00/TABELA PROPRIA 7,29% | 18.657.063.057,13; líquido das classes 12.593.725.709,18 + 2.660.963.804,09 + 529.321.644,96 = 15.784.011.158,23; 4; mesmas 3 chaves (`C_01`, `C_02`) | zero |

**Veredito:** divergência zero nos dez números. A convenção de fronteira da classe A (chave que cruza 80% fica em B) é a mesma nos dois lados.

**Nota sobre 7b:** a revisão mostrou que o escopo painel do 2º semestre (22,98%) depende de eventos ≥ R$ 1 mi fora de R2; com S1 cai para 7,24%. A análise não tinha calculado essa combinação; ela foi acrescentada e entra em `E_tiss_taxas.csv` como população `escopo_painel_s1`. O relatório usa a versão com S1 como leitura principal da comparação externa e mostra a outra ao lado.


## Adendo

Rodado em 2026-11-18 17:57:51 → 17:57:55, com o mesmo R2 de `review/recalculate.py` (blocos 11 e 12 acrescentados ao script e ao CSV). Os números anteriores não mudaram.

**11. Taxa na população principal excluindo eventos com informado ≥ limiar**

| Limiar (R$) | Excluídos | Taxa valor | Taxa número |
|---|---|---|---|
| 250.000 | 29.824 | 0,0665 | 0,4201 |
| 500.000 | 9.746 | 0,0682 | 0,4210 |
| 1.000.000 | 4.984 | 0,0692 | 0,4213 |
| 2.000.000 | 3.661 | 0,0702 | 0,4214 |
| 5.000.000 | 2.417 | 0,0719 | 0,4214 |
| 10.000.000 | 1.346 | 0,0745 | 0,4214 |

O limiar de 1.000.000 reproduz exatamente o S1 (7.975.313 eventos; 0,0692 / 0,4213). A referência sem corte é 0,1237 em valor.

**12. Principal, informado ≥ R$ 1.000.000 e glosa ≥ 0,99 × informado**

- Eventos: 564
- Σ glosa: R$ 11.286.548.218,06, ou seja, 58,99% da glosa do principal
- 97,16% deles estão no 2º semestre de 2025
- 54,08% têm ID começando com '74139'

### Comparação do adendo com as tabelas da análise (2026-11-18)

| Nº | Recálculo (R2 próprio) | Análise (`D_limiares_informado.csv`, `D_eventos_ge1mi_glosa99.csv`) | Divergência |
|---|---|---|---|
| 11 | 6,65% / 6,82% / 6,92% / 7,02% / 7,19% / 7,45% (cortes 250 mil a 10 mi); eventos excluídos 29.824 / 9.746 / 4.984 / 3.661 / 2.417 / 1.346 | idem | zero |
| 12 | 564 eventos; 58,99% da glosa do principal; 97,16% no 2º semestre; 54,08% no bloco 74139 | 564; 59,0%; 97,2%; 54,1% | zero |

## Reexecuções

- **18/11/2026, no estudo original.** Reexecução sequencial completa, da extração dos zips às figuras, sem download, em cerca de 5,5 minutos. A prova de contagem saiu idêntica (972 de 972 arquivos). Dos 62 CSV, 60 saíram com SHA-256 idêntico. Os 2 restantes diferem a cada execução sem mudança de conteúdo: `B_pct_glosado_quantis.csv` por ruído de ponto flutuante da soma paralela do DuckDB (diferença máxima de 3,3e-15) e `q4_escala_por_bloco_id.csv` pela ordem de blocos empatados.
- **03/12/2026, neste repositório.** Os scripts adaptados (sem caminhos absolutos, com `GLOSA_DATA_DIR`) foram rodados duas vezes: a partir dos 972 zips da ANS (SHA-256 conferido contra `manifest/MANIFESTO.csv`) e a partir do snapshot de parquets do Release v1.0.0. Nos dois casos: prova de contagem 972 de 972, as 62 tabelas iguais às originais por valor (`scripts/compare_tables.py`; as mesmas 2 tabelas acima diferem só em bytes), os 33 números de `expected/numbers.json` conferidos por `make check-numbers` e as 5 figuras idênticas byte a byte.

- **Depois da conferência (03/12/2026).** Por regra de publicação, as estatísticas do PDA 057 em recortes com 1 ou 2 operadoras passaram a ser suprimidas em `E_comparacao.csv`, `E_pda057_estatisticas.csv` e `E_salto_2025_02_pda.csv` (`docs/limites.md`, item 31a). Essas três tabelas diferem das originais só nessas células e na coluna `suprimido_n_menor_3`; as outras 59 seguem iguais, e nenhum número de `expected/numbers.json` vem delas.
