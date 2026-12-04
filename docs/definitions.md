# Study definitions

*English translation of [`definicoes.md`](definicoes.md). If the two differ, the Portuguese version prevails.*

> Reading note. The original text below was written before the results of B to E. Rules R1, R2 and S1 entered by amendment, after measuring data quality and seeing the top-level rates, and **are not pre-registration** in the strict sense (see Amendment 3). The amendments are kept as they were recorded, with date and time.

## Original text (written before any result of B to E)

Recorded on 2026-11-18, before running analyses. Any later change enters as a **dated amendment** at the end of this file, with the reason, without erasing the original text.

## Population

- **Main base:** all events of the CONS HOSPITAL 2025 (27 UFs, `ANO_MES_EVENTO` 2025-01 to 2025-12), with no rows removed. If the profile shows a repeated ID in the CONS, the analysis uses the pair (ID, file) as the unit and the repetition is reported; nothing is deduplicated without an amendment.
- **Scope comparable to the PDA 057 ("panel scope"):** events with `LG_VALOR_PREESTABELECIDO = 0`. This is the only exclusion in the sheet that the data allow reproducing (reimbursement, own network, direct supply and intermediary are not observable).

## Event groups

- **With denial:** `VL_EVENTO_GLOSA > 0`.
- **Without denial:** `VL_EVENTO_GLOSA = 0`.
- **Null or negative denied amount:** separate group, reported, outside the two above.
- Mandatory subdivision, because the question speaks of "paid": within each group, `VL_EVENTO_PAGO > 0` × `VL_EVENTO_PAGO = 0` (× negative, if it exists).
- The executive's "paid without denial" = without denial **and** paid > 0. "Paid with denial" = with denial **and** paid > 0.

## Measures

- **Volume:** number of events.
- **Average ticket:** mean of `VL_EVENTO_INFORMADO` per event (main) and mean of `VL_EVENTO_PAGO` (secondary). **Median** of both.
- **Claim denial rate by value:** Σ `VL_EVENTO_GLOSA` ÷ Σ `VL_EVENTO_INFORMADO` (value-weighted), in the cut.
- **Claim denial rate by count:** events with denial ÷ total events, in the cut.
- **Cuts of B:** size, modality (`NM_MODALIDADE`), provider UF, and total.

## Reconciliation (A)

- `informado − pago` (billed − paid) **is not a denied amount**. The decomposition reports: Σ billed, Σ paid, Σ denied and the **residual** = billed − paid − denied, by UF and month, and the part of the residual attributable to each class: (a) paid = 0 and denied = 0; (b) pre-established value; (c) events with an item in a package (`IND_PACOTE=1` in the DET); (d) events with `VL_ITEM_PAGO_FORNECEDOR > 0`; (e) paid > billed; (f) remainder. Classes may overlap: reporting is in cascade, in the order above, each event in the first class that catches it.
- "Closed event" in the sense of the PDA 057 sheet: paid + denied ≥ billed − 1. Reported as a proportion, by value and by count.

## ABC curve (C)

- **Item key:** (`CD_TABELA_REFERENCIA`, `CD_PROCEDIMENTO`). The code alone collides across tables.
- **Criterion 1 (exposure):** sum of `VL_ITEM_EVENTO_INFORMADO` by key, separately for items of events **with denial** and items of events **without denial**. It measures **where the billed amount lies** in events that suffered some denial, it does **not** measure the item's denied amount. Every item of an event with denial counts, even if the event's denied amount is minimal. Sensitivity: redo with "event with denial ≥ 1% of billed".
- **Criterion 2 (difference at the item):** for each item with `VL_ITEM_EVENTO_PAGO > 0`, d = billed − item paid. Two sums are reported per key: **net** (Σ d, includes negative d) and **positive only** (Σ max(d,0)). It measures how far the item's paid amount fell below what was billed, **with no proof that the difference is a denial** (it may be table, negotiation, quantity, package). Items with paid = 0 are left out (they may be unprocessed, package or apportionment).
  - This criterion is only interpretable if the DET semantics test shows that the item's billed and paid amounts are on the same basis (both totals). If they are not, criterion 2 is reported as **not interpretable**, with the evidence, by amendment.
- **ABC classes:** sorted by descending value; A = items up to 80% cumulative, B = 80% to 95%, C = rest. Number of keys and % of value in each class are reported.
- **Separate treatment:** `IND_TABELA_PROPRIA = 1`, tables 90/98 (health plan operator packages), `IND_PACOTE = 1` and events with `LG_VALOR_PREESTABELECIDO = 1`. The curve is shown with and without them and how much value each group represents.
- **Comparison between criteria:** overlap of class A keys (number and % of value), and rank correlation between the two rankings on the common keys.
- Procedure label: TUSS 22 version 202609 (name only; not used in any calculation).

## Outliers (D), rule fixed before seeing B

- An event is an outlier if `VL_EVENTO_INFORMADO` > the 99.9th percentile of the 2025 national distribution (all events with billed > 0), **or** `VL_EVENTO_INFORMADO ≤ 0`, **or** `VL_EVENTO_GLOSA > VL_EVENTO_INFORMADO`, **or** `VL_EVENTO_PAGO > 2 × VL_EVENTO_INFORMADO` (with billed > 0).
- B is redone without these events and by semester (2025-01..06 and 2025-07..12).

## External consistency (E)

- PDA 057, periods 2025-01 and 2025-02, only health plan operators with medical-hospital segmentation.
- The panel has no denominator: the **median and simple mean across health plan operators** of % initial denial and % final denial, by size and modality, are compared with the TISS **weighted rate** in the panel scope (open TISS does not identify the health plan operator, so there is no median across health plan operators on the TISS side). The difference in unit (weighted × across health plan operators) is declared as a limit of the comparison.
- `VL_EVENTO_GLOSA` is compared with both (initial and final) because the dictionary does not say which one it is.

## CNES context (G, optional)

- CNES 202609 (ST + LT). Hospital = `TP_UNIDADE` 05 (general hospital) or 07 (specialized hospital). Count and beds by municipality (6-digit IBGE).
- Classes: 1, 2–3, 4–10, >10 hospitals, and "municipality omitted by ANS" as its own class.
- Result published only for classes; municipalities with <4 hospitals never appear individually. Internal list, not published.
- The time lag CNES 202609 × 2025 events is declared.

## Clinical dimensions (H, optional)

- Claim denial rate (by value and count) by character of care, type of hospitalization, CID_1 chapter (initial letter grouped into ICD-10 chapters) and REM remuneration model. In the REM, each event is classified as **single model** (code) or **mixed**; values come from the CONS, never added after the join.

## General rules

- Every figure in the report points to a CSV in `results/tables/` and the script that generated it.
- No causal language; no national loss estimate; no denial cause.
- TISS coverage is incomplete and variable by health plan operator: warning next to each national result.

---

## Amendment 1 (2026-11-18 16:36:04): billed amounts on an invalid scale (before running B to E)

**Reason (measured fact, `analysis/01_qualidade_escala.py`, tables `results/tables/q1`–`q7`):** 132,940 DET items with paid > 0 have billed/paid of the order of 10³; 84,284 of them exactly 1000× (±0.1%). Example in the official CSV `SP_202509_HOSP_CONS.csv`: event with billed 234058260 (no decimals), paid 231235.31, denied 233827024.69; in the DET, items with billed 69180 and paid 69.18. 23,902 events (0.30%) have at least one such item and add up to R$ 438.9 billion of the R$ 593.5 billion billed and R$ 438.4 billion of the R$ 457.6 billion denied; 98.3% of the events in the ID block 74139xxxxx have the signal; concentration in Insurer/Large and Sep–Nov/2025. **Inference:** scale error in the billed amount, present in the published file. The origin (health plan operator or ANS) cannot be determined and will not be investigated.

**New rules:**
- **R1 item at ×1000 scale:** item with paid > 0 and billed/paid between 999 and 1001.
- **R2 event "billed amount not measurable":** event with ≥1 R1 item. **Left out of numerator and denominator in B, C, D, E, G and H.** Not corrected (dividing by 1000 does not recover the denied amount, which in these events is ≈ billed − paid). Analysis A reports the raw totals next to the segregated ones.
- **Main population of B–H:** all events except R2. In the ABC curve, the items of R2 events are all left out.
- **Mandatory sensitivity S1 (reported together with the main population, not only in D):** besides R2, exclude events with billed ≥ R$ 1,000,000. Reason: 4,984 events ≥ R$ 1 million remain without the R1 signal, with R$ 46.7 billion billed and R$ 11.7 billion denied; part is plausible (stays of 86–110 days) and part is not (1-day stay, billed R$ 8.7 million and paid R$ 1 thousand; items with a ratio ~10³ not exact; R$ 33.8 billion in items with zero paid). The rule does not use the denied amount. The rate by value changes from 12.4% (main) to 6.9% (S1); the rate by count of events barely changes (42.1%).
- **Panel scope (E):** main + `LG_VALOR_PREESTABELECIDO=0` + **closed event** (paid + denied ≥ billed − 1), which reproduces the definition of "closed claim form" in the PDA 057 sheet.
- **Outliers (D):** the 99.9th percentile of the original rule is now computed **after** removing R2.
- **DET without value:** 2,618,714 rows (528,344 events) have billed and paid null; they are left out of the ABC sums and counted separately.
- **Consistency facts measured (q7):** sum of DET billed = CONS billed in 99.2% of events; sum of DET paid = CONS paid in 99.99996%; `VL_ITEM_PAGO_FORNECEDOR` is **not** added to `VL_ITEM_EVENTO_PAGO` (where there is a supplier, DET paid = CONS paid in 100%; paid + supplier = CONS paid in 0.2%). Hence the item values are totals and criterion 2 of the ABC is interpretable.

---

## Amendment 2 (2026-11-18 16:46:28): item 5 added to the request (type of establishment and legal nature)

**Request:** tabulate the same values (volume, ticket, claim denial rate) by type of establishment of the performing provider (CNES classification) and by legal nature, without identifying the establishment; if there is an impediment, state the basis.

**Fact:** the CONS/DET/REM has no CNES, CNPJ, type of establishment or legal nature of the provider (dictionary; `docs/data-dictionary.md`). Tabulation **at provider level is impossible** with the open data. The basis is researched in a primary source and recorded in `docs/legal-basis.md` (declared by ANS × possible legal basis not declared).

**What is done (ecological approximation, labeled as such):** the event is linked to the **CNES profile of the provider's municipality** (CNES ST 202609), not to the establishment.
- Hospitals = `TP_UNID` 05 (general) and 07 (specialized). Legal nature by the 1st digit of `NAT_JUR`: 1 public administration; 2 business entity; 3 non-profit (4/5 if they appear: natural person/international organization).
- Municipality profile: (a) **type**, general only, specialized only, mixed; (b) **nature**, "predominant" class if ≥ 2/3 of the municipality's hospitals belong to one group, otherwise "mixed"; also the version by beds (`LEITHOSP`). (c) **count** 1, 2–3, 4–10, >10 hospitals (analysis G).
- Events with a municipality omitted by ANS and municipalities without a 05/07 hospital in CNES form their own classes.
- Publication rule: only aggregated classes; no row per municipality; no class with fewer than 4 municipalities **or** with any municipality of < 4 hospitals published in isolation, municipalities with < 4 hospitals enter only summed in the classes "1" and "2–3" of the count and in the aggregate class of the profile; list of municipalities in an internal file, outside this repository (not published).
- **Declared limit:** the rate of a class is that of events that occurred in municipalities with that profile, not that of hospitals of that type/nature; the event may have occurred in any hospital in the municipality (including a non-hospital: the CONS only requires the hospitalization summary claim form). Time lag CNES 202609 × 2025 events.
- Main population and S1 as in Amendment 1.

---

## Amendment 3 (2026-11-18 17:19:17): main reading of the rate by value (after the results; declared as such)

**Time transparency:** this amendment is written **after** knowing the rates (q5, B, D) and the adversarial reading (`docs/adversarial-reading.md`, A1 and M3). Amendment 1 was also recorded ~1 minute after `q5_cenarios_taxa_glosa.csv`, which already carried 12.4% and 6.9%; therefore S1 is **not** pre-registration in the strict sense: it is a quality rule defined after measuring the data. The report text must say so.

**Facts that motivate it (CSV):** `D_limiares_informado.csv`: with a cutoff of the event's billed amount between R$ 250 thousand and R$ 5 million, the rate by value stays between 6.65% and 7.19% (R$ 10 million: 7.45%); without cutoff, 12.37%. `D_eventos_ge1mi_glosa99.csv`: 564 events of the main population with billed ≥ R$ 1 million and denied share ≥ 99% add up to 59.0% of the main population's denied amount; 97.2% in the 2nd semester; 54.1% in the ID block 74139 (where 98.3% of events are R2). ANS stated in the dataset forum on dados.gov.br (05/08/2026, edition prior to 09/11) inconsistencies in `VL_ITEM_EVENTO_INFORMADO` sent by some health plan operators in 2025 and recommended excluding outliers (forum of the "Procedimentos Hospitalares por UF" dataset on dados.gov.br, https://dados.gov.br/dados/conjuntos-dados/procedimentos-hospitalares-por-uf).

**Reading rule (does not change any calculation):**
- The claim denial rate by value is presented as a **sensitivity range to cutoffs of extreme values**: 6.7% to 7.2% (cutoffs of R$ 250 thousand to R$ 5 million), with S1 (R$ 1 million; 6.9%) as the reference point of the tables. The value without cutoff (12.4%) is always shown alongside, with the explanation that 59% of its denied amount comes from 564 events with a profile compatible with the scale error (inference).
- No exclusion is made for denied share ≥ 99% (selection on the outcome); the number only describes the weight of these events.
- The rate by count of events (42.1%) is stable between main and S1, but not "in any cutoff" (raw 42.3%; panel scope 46.9%; denied share ≥ 1% of billed 30.6%).
- Results by value for small cuts (UF, classes of G) indicate how many events ≥ R$ 1 million exist in the cut when the main/S1 pair diverges.

**Deviations recorded without a prior amendment (B6):** beds in G come from `QT_EXIST` of CNES LT 202609, not from `LEITHOSP` (0/1 indicator in the ST); the dimension "hospitalization regime" was added to H. Criterion "denied share ≥ 1%": D counts events with billed ≤ 0 and denied > 0 as ≥ 1% (118 more events than C).

> Correction to Amendment 3 (2026-11-18 17:21:34): the lower limit rounded to one decimal is **6.6%** (6.647% in `D_limiares_informado.csv`), not 6.7%. The correct range is 6.6% to 7.2%.
