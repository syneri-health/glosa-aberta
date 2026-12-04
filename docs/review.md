# Review: how the study was checked

*English translation of [`revisao.md`](revisao.md). If the two differ, the Portuguese version prevails.*

Study conducted by Leandro César, from the questions and definitions to the final review. The analysis was kept separate from the checking, in three layers:

1. **Separate recalculation.** The ten main numbers were recalculated from scratch in `review/recalculate.py`, a script written only from the definitions in words, without reusing the code in `analysis/` and without consulting the results tables or the dataset profile. It reached the same values (details below).
2. **Adversarial reading.** After the report, a reading designed to try to overturn the conclusions recalculated numbers on the parquet files (`review/adversarial/`) and pointed out 19 problems. It overturned the range previously proposed for the denial rate by value (6.9% to 12.4%), and the text was corrected to the current reading (6.6% to 7.2% with extreme-value cutoffs, 12.4% without a cutoff alongside). Full record in `docs/adversarial-reading.md`.
3. **Re-execution.** The study was re-executed from scratch, from extracting the zips to the figures, and the tables came out identical (see "Re-executions" at the end).

There was no external peer review. The cutoff rules (R2 and S1) were defined after looking at the data and are not pre-registered (`docs/definitions.md`, Amendment 3).

# Separate recalculation of ten numbers

- Start: 2026-11-18 16:42:03 · End of calculation: 2026-11-18 16:42:47 (report written afterwards)
- Script: `review/recalculate.py` (DuckDB 1.5.2, memory_limit 8GB, 8 threads, temporary files deleted at the end). Results: `review/recalculated_numbers.csv`.
- The recalculation did not read `analysis/`, the results tables, the `flags_evento.parquet` flagging, or the dataset profile.

## Method (implementation of the definitions in words)

- R2 = distinct DET IDs with some item `VL_ITEM_EVENTO_PAGO > 0` and `informado/pago BETWEEN 999 AND 1001`. Flagged in CONS by `ID IN r2`.
- Main = CONS without R2. S1 = main with `VL_EVENTO_INFORMADO < 1.000.000,00`.
- Rates: value = Σ denied amount/Σ billed amount; count = mean of `(glosa>0)`.
- Median = DuckDB `median()` (continuous interpolation, same as `quantile_cont(0.5)`).
- Panel = main, `LG_VALOR_PREESTABELECIDO = 0`, `pago + glosa ≥ informado − 1`; half-year by `ANO_MES_EVENTO`.
- ABC: key (CD_TABELA_REFERENCIA, CD_PROCEDIMENTO); R2 items and items with null billed amount excluded; linked events by semi-join (`ID IN ...`). Descending order of value, ties broken by key; class A = cumulative % (including the key itself) ≤ 80%; +1 (the key that crosses 80%) is also recorded.

## The ten numbers

| # | Item | Value |
|---|---|---|
| 1 | Gross: events / Σ billed / Σ paid / Σ denied | 8,004,199 / R$ 593,500,164,637.41 / R$ 89,150,719,653.30 / R$ 457,556,211,170.37 |
| 2 | R2: events / Σ billed / Σ denied | 23,902 / R$ 438,877,971,431.56 / R$ 438,423,926,278.76 |
| 3 | Main (7,980,297 ev.): value rate / count rate | 0.1237 / 0.4213 |
| 4 | S1 (7,975,313 ev.): value rate / count rate | 0.0692 / 0.4213 |
| 5 | Paid without denial: n / mean billed / median billed / mean paid / median paid | 3,763,396 / 13,201.88 / 4,396.39 / 8,942.94 / 3,843.87 |
| 6 | Paid with denial: same | 3,082,585 / 26,452.82 / 8,620.04 / 17,861.44 / 7,207.71 |
| 7 | Panel, value rate 2025-S1 / 2025-S2 | 0.0932 (3,118,970 ev.) / 0.2298 (3,169,937 ev.) |
| 7 | Panel + S1 cutoff, 2025-S1 / 2025-S2 | 0.0878 (3,118,542 ev.) / 0.0724 (3,169,041 ev.) |
| 8 | P99.9 of billed amount (main, inf>0) | R$ 588,603.95 |
| 9 | Criterion 1: Σ / keys / class A (≤80% · with the one that crosses) | R$ 84,500,634,593.63 / 36,919 / 125 · 126 |
| 9 | Top 3 | 63\|031 R$ 25,957,880,428.53 (30.72%); 63\|029 R$ 12,640,938,456.85 (14.96%); 00\|TABELA PROPRIA R$ 6,529,458,797.44 (7.73%) |
| 10 | Criterion 2: Σ max(d,0) / Σ net d / keys / class A | R$ 18,657,063,057.13 / R$ 15,784,011,158.23 / 43,176 / 4 · 5 |
| 10 | Top 3 | 63\|031 R$ 9,366,868,141.73 (50.21%); 63\|029 R$ 2,640,343,976.70 (14.15%); 00\|TABELA PROPRIA R$ 1,360,544,558.89 (7.29%) |

Rates are stored with 6 decimal places in the CSV.

## Sanity checks

1. **Unique ID in CONS**: 8,004,199 rows = 8,004,199 distinct IDs, 0 nulls. Semi-joins do not duplicate.
2. **DET × CONS by event** (tolerance R$ 1): every CONS event has DET and every DET ID is in CONS. Σ paid of the items = paid of the event in 8,004,196 of 8,004,199; Σ billed matches in 7,942,335 (61,864 differ, 0.77%).
3. **Sums and identities in CONS**: Σ billed by UF (27 UFs, none null) closes exactly with the total; no null values and no negative denied amount; however, 2,091,436 events (26%) have `informado ≠ pago + glosa` (tol. R$ 1), which is why the panel's "closed" filter matters.

Note: R2 concentrates 74% of the gross billed amount and 96% of the gross denied amount with 0.3% of the events; the panel jump in 2025-S2 (0.2298) disappears with the S1 cutoff (0.0724), indicating remaining events ≥ R$ 1 million outside R2.

## Comparison with the analysis tables

Done on 2026-11-18, comparing `review/recalculated_numbers.csv` with the tables in `results/tables/`. The recalculation started only from the definitions in words.

| No. | Number | Recalculation | Analysis (table) | Divergence |
|---|---|---|---|---|
| 1 | Gross: events; Σ billed; Σ paid; Σ denied | 8,004,199; 593,500,164,637.41; 89,150,719,653.30; 457,556,211,170.37 | same (`A_reconciliacao_total.csv`; `q5_cenarios_taxa_glosa.csv`) | zero |
| 2 | R2: events; Σ billed; Σ denied | 23,902; 438,877,971,431.56; 438,423,926,278.76 | 23,902 (`q2`, sum of the classes `evento_escala=true`: 85,294,334,911.56 + 353,583,636,520.00 = 438,877,971,431.56; denied 85,176,741,196.20 + 353,247,185,082.56 = 438,423,926,278.76) | zero |
| 3 | Main: value rate; count rate | 0.1237; 0.4213 | 0.12373569…; 0.42134935… (`q5`, `B_taxas_glosa.csv`) | zero |
| 4 | S1: value rate; count rate | 0.0692; 0.4213 | 0.06917858…; 0.42130183… (`q5`) | zero |
| 5 | Paid without denial: n; mean/median billed; mean/median paid | 3,763,396; 13,201.88/4,396.39; 8,942.94/3,843.87 | same (`B_resumo_executivo.csv`) | zero |
| 6 | Paid with denial: same | 3,082,585; 26,452.82/8,620.04; 17,861.44/7,207.71 | same (`B_resumo_executivo.csv`) | zero |
| 7 | Panel scope, value rate 1st/2nd half-year | 0.093195 (3,118,970 ev.) / 0.229823 (3,169,937 ev.) | 0.09319511 / 0.22982329, same numbers of events (`E_tiss_taxas.csv`) | zero |
| 7b | Panel scope with S1 cutoff | 0.087816 / 0.072423 | **not calculated by the analysis** | gap, not divergence; added to E after this review (see note) |
| 8 | P99.9 of billed amount (main, billed>0) | 588,603.95 | 588,603.95 (`D_cortes_outliers.csv`) | zero |
| 9 | Criterion 1: Σ; no. of A keys; top 3 | 84,500,634,593.63; 125 (126 including the one that crosses 80%); 63/031 30.72%, 63/029 14.96%, 00/TABELA PROPRIA 7.73% | 84,500,634,593.63; 125; same 3 keys and values (`C_01_classes.csv`, `C_02_top50.csv`) | zero |
| 10 | Criterion 2: Σ max(d,0); Σ d; no. of A keys; top 3 | 18,657,063,057.13; 15,784,011,158.23; 4 (5); 63/031 50.21%, 63/029 14.15%, 00/TABELA PROPRIA 7.29% | 18,657,063,057.13; net of the classes 12,593,725,709.18 + 2,660,963,804.09 + 529,321,644.96 = 15,784,011,158.23; 4; same 3 keys (`C_01`, `C_02`) | zero |

**Verdict:** zero divergence in the ten numbers. The boundary convention for class A (the key that crosses 80% stays in B) is the same on both sides.

**Note on 7b:** the review showed that the panel scope for the 2nd half-year (22.98%) depends on events ≥ R$ 1 million outside R2; with S1 it falls to 7.24%. The analysis had not calculated this combination; it was added and enters `E_tiss_taxas.csv` as population `escopo_painel_s1`. The report uses the version with S1 as the main reading of the external comparison and shows the other alongside.


## Addendum

Run on 2026-11-18 17:57:51 → 17:57:55, with the same R2 as `review/recalculate.py` (blocks 11 and 12 added to the script and to the CSV). The previous numbers did not change.

**11. Rate in the main population excluding events with billed amount ≥ threshold**

| Threshold (R$) | Excluded | Value rate | Count rate |
|---|---|---|---|
| 250,000 | 29,824 | 0.0665 | 0.4201 |
| 500,000 | 9,746 | 0.0682 | 0.4210 |
| 1,000,000 | 4,984 | 0.0692 | 0.4213 |
| 2,000,000 | 3,661 | 0.0702 | 0.4214 |
| 5,000,000 | 2,417 | 0.0719 | 0.4214 |
| 10,000,000 | 1,346 | 0.0745 | 0.4214 |

The 1,000,000 threshold exactly reproduces S1 (7,975,313 events; 0.0692 / 0.4213). The reference without cutoff is 0.1237 by value.

**12. Main, billed amount ≥ R$ 1,000,000 and denied amount ≥ 0.99 × billed amount**

- Events: 564
- Σ denied: R$ 11,286,548,218.06, that is, 58.99% of the main population's denied amount
- 97.16% of them are in the 2nd half of 2025
- 54.08% have an ID starting with '74139'

### Comparison of the addendum with the analysis tables (2026-11-18)

| No. | Recalculation (own R2) | Analysis (`D_limiares_informado.csv`, `D_eventos_ge1mi_glosa99.csv`) | Divergence |
|---|---|---|---|
| 11 | 6.65% / 6.82% / 6.92% / 7.02% / 7.19% / 7.45% (cutoffs 250 thousand to 10 million); excluded events 29,824 / 9,746 / 4,984 / 3,661 / 2,417 / 1,346 | same | zero |
| 12 | 564 events; 58.99% of the main population's denied amount; 97.16% in the 2nd half-year; 54.08% in the 74139 block | 564; 59.0%; 97.2%; 54.1% | zero |

## Re-executions

- **18/11/2026, in the original study.** Full sequential re-execution, from extracting the zips to the figures, without download, in about 5.5 minutes. The count proof came out identical (972 of 972 files). Of the 62 CSVs, 60 came out with identical SHA-256. The remaining 2 differ on every run without any change in content: `B_pct_glosado_quantis.csv` because of floating-point noise from DuckDB's parallel sum (maximum difference of 3.3e-15) and `q4_escala_por_bloco_id.csv` because of the order of tied blocks.
- **03/12/2026, in this repository.** The adapted scripts (without absolute paths, with `GLOSA_DATA_DIR`) were run twice: from the 972 ANS zips (SHA-256 checked against `manifest/MANIFESTO.csv`) and from the parquet snapshot of Release v1.0.0. In both cases: count proof 972 of 972, the 62 tables equal to the originals by value (`scripts/compare_tables.py`; the same 2 tables above differ only in bytes), the 33 numbers in `expected/numbers.json` checked by `make check-numbers`, and the 5 figures identical byte for byte.

- **After the check (03/12/2026).** As a publication rule, PDA 057 statistics in cuts with 1 or 2 operators are now suppressed in `E_comparacao.csv`, `E_pda057_estatisticas.csv` and `E_salto_2025_02_pda.csv` (`docs/limitations.md`, item 31a). These three tables differ from the originals only in those cells and in the `suprimido_n_menor_3` column; the other 59 remain identical, and no number in `expected/numbers.json` comes from them.
