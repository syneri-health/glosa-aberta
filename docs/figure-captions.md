# Figure captions

*English translation of [`legendas-figuras.md`](legendas-figuras.md). If the two differ, the Portuguese version prevails.*

Script: `analysis/30_figuras.py` (`python analise/30_figuras.py`). All numbers come from the CSVs in `results/tables/`. Terms: "main" = without events whose billed amount is on an invalid scale (R2); "S1" = main without events with billed amount ≥ R$ 1 million (Amendments 1 and 2 of `docs/definitions.md`). TISS coverage is incomplete and varies by health plan operator in all of them.

## F1, `f1_qualidade_escala.png`
- **Title:** Without the extreme values, the claim denial (glosa) rate by value stays between 6.6% and 7.2%; with them, it reaches 12.4% (and 77.1% in the raw data).
- **Shows:** claim denial rate by value (and by count, as a label) under four treatments: raw 77.1%; panel scope 16.8%; main 12.4%; S1 6.9%. Annotation: 23,902 events (0.3%) with an item on an invalid scale account for R$ 438 billion of the R$ 458 billion of gross denied amount (95.8%).
- **Additions (adversarial reading):** 5th bar = range of extreme-value cutoffs R$ 250 thousand to R$ 5 million (6.6% to 7.2%; by count 42.0% to 42.1%); the box shows 564 events ≥ R$ 1 million with denied amount ≥ 99% that add up to 59% of the main population's denied amount; the rate by count varies less (42.3% raw, 46.9% panel, 42.1% main and S1), but it is not stable under every cutoff.
- **CSV:** `q5_cenarios_taxa_glosa.csv` (scenarios 0, 3, 1, 4); `q2_classes_escala.csv`; `D_limiares_informado.csv` (year, cutoffs 250 thousand to 5 million); `D_eventos_ge1mi_glosa99.csv` (total row).
- **Cannot be concluded:** which rate is the "true" one; that the scale error belongs to the health plan operator or to the ANS (origin cannot be determined); that the rate by count is immune to error (it is only shown that it does not vary with these cutoffs). Panel scope also includes the exclusion of pre-set values and only closed events; it is not comparable to the main rate without this caveat.

## F2, `f2_pago_com_sem_glosa.png`
- **Title:** Events paid with a claim denial have larger billed and paid amounts than events paid without one.
- **Shows:** events with paid > 0, without denial × with denial, main (solid) and S1 (hatched): volume, mean and median of the billed amount and of the paid amount.
- **CSV:** `B_resumo_executivo.csv` (groups `pago_sem_glosa`, `pago_com_glosa`).
- **Cannot be concluded:** that the claim denial depends on the value or size of the event (a larger event has more items, more chance of any denial); nor the cause of the denial. The main mean is sensitive to extreme values (compare with S1); the median barely changes.

## F3, `f3_taxa_porte_modalidade.png`
- **Title:** The claim denial rate by value varies across sizes and modalities, and falls when events with billed amount ≥ R$ 1 million are excluded.
- **Shows:** rate by value by size (porte) and modality of the health plan operator, main × S1; right-hand column = rate by count (main).
- **CSV:** `B_taxas_glosa.csv` (cuts PORTE and NM_MODALIDADE; `total` row in the internal footer).
- **Cannot be concluded:** performance difference between health plan operators (the open TISS does not identify the health plan operator; size and modality are groupings); a ranking of modalities when the main→S1 drop is large (Seguradora: 18.2% → 6.0%) without considering the quality of the billed amount.

## F4, `f4_abc_criterio1.png`
- **Title:** In hospitalizations with a claim denial, 4 keys account for 61.0% of the billed amount in the items.
- **Shows:** ABC (Pareto) curve criterion 1 (sum of `VL_ITEM_EVENTO_INFORMADO` by table+code key, items of events with a denial, main population): 15 largest keys, % of value and cumulative %. Lower panel: 5 largest keys without own table, packages and groups of table 63. Short labels written by hand from `rotulo` in the CSV; packages (table 98) appear as "Pacote da operadora (código)".
- **CSV:** `C_02_top50.csv` (curve `c1_com`); `C_04b_top10_entram_saem.csv` (`sem_trat_sem63`); `C_01_classes.csv` (totals).
- **Cannot be concluded:** that the item was denied (the denial is on the event, not on the item); that the keys at the top are the ones that generate the most denials; the lower panel is not a "denial ranking" nor is it comparable in percentage to the upper one.

## F5, `f5_tiss_vs_pda057.png`
- **Title:** By size and half-year, the TISS rate (panel scope S1) ranges from 5.9% to 9.2%; the PDA 057 median, from 1.6% to 4.6%.
- **Subtitle (mandatory):** Different units: TISS = value-weighted rate of hospitalization events; PDA 057 = median across health plan operators, claims (guias) of all types according to the data sheet (inference: includes outpatient). Not directly comparable.
- **Shows:** for Large (Grande), Medium (Médio) and Small (Pequeno), in 2025-01 (1st half) and 2025-02 (2nd half): TISS rate by value in panel scope S1 (filled circle) and in panel scope with events ≥ R$ 1 million (empty circle; Large/2nd half = 25.9%, off the scale, indicated by an arrow); median across health plan operators of PDA 057 in initial denial (square) and final denial (diamond). Values per row in text.
- **CSV:** `E_comparacao.csv` (cut `porte`; columns `tiss_taxa_glosa_valor_escopo_painel_s1`, `tiss_taxa_glosa_valor_escopo_painel`, `mediana_inicial`, `mediana_final`). `E_diferencas_escopo.csv` lists the differences in definition.
- **Cannot be concluded:** that TISS is "above" or "below" PDA 057 (unit of analysis, aggregation, type of care and period differ; there is no median across health plan operators on the TISS side); which of the two PDA denial measures (initial or final) corresponds to `VL_EVENTO_GLOSA`; that the panel scope fully reproduces the data sheet (reimbursement, own network, direct supply and intermediary are not observable). The Large/2nd half difference between panel and S1 (25.9% × 7.5%) shows the sensitivity to events ≥ R$ 1 million.
