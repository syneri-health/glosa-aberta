# Claim denials in hospital stays in the open TISS data from ANS (2025)

*English translation of [`relatorio.md`](relatorio.md). If the two differ, the Portuguese version prevails.*

Descriptive and reproducible study. Data: open TISS data from ANS, HOSPITAL segment, events from January to December 2025, files republished on 09/11/2026 (972 files; 8,004,199 hospital stay events). Collection and analysis on 18/11/2026.

**General note, valid for every national number in this document.** Coverage of the open TISS data is incomplete and varies by health plan operator (it depends on what each operator sends and is not observable in the data). No number here is a national estimate of claim denials (glosa), of losses, or of the performance of any operator, hospital or product.

## How to read the numbers

| Term | Meaning |
|---|---|
| Event | Hospital stay (inpatient summary claim form and the forms linked to it). The denial is measured at event level, not at procedure or item level. |
| Raw | The 8,004,199 events, with nothing removed. |
| R2 | 23,902 events with at least one item whose billed amount is about 1,000 times the paid amount (scale error in the published billed amount). They are left out of both numerator and denominator in B to H. Rule defined by Amendment 1 of `docs/definitions.md` after measuring data quality (see note below). |
| Main | Raw minus R2: 7,980,297 events. This is the population of the answers. |
| S1 | Main minus events with a billed amount of R$ 1 million or more: 7,975,313 events. It is the sensitivity reference, shown next to the main population in every result by value. It is not a floor: see finding 3. |
| Rate by value | Sum of denied amounts divided by the sum of billed amounts. |
| Rate by count | Events with a denial (denied amount greater than zero) divided by the total number of events. |
| Paid without denial | Event with denied amount equal to zero and paid amount greater than zero. |
| Paid with denial | Event with denied amount greater than zero and paid amount greater than zero. |

**Method note on R2 and S1.** Neither R2 nor S1 is a pre-registration in the strict sense. Amendment 1 was recorded about one minute after the table `q5_cenarios_taxa_glosa.csv` already showed 12.4%, 6.9% and 42.1%, and Amendment 3 was written after the rates and the adversarial reading were known. They are quality rules defined after measuring the data. The mitigation is that the rate is stable across different cut thresholds (finding 3, `D_limiares_informado.csv`).

Types of statement: **Fact** is what was measured and is in a table; **Inference** is a reading that follows from the fact through explicit reasoning; **Hypothesis** is a possible explanation that the data cannot test.

---

## Five findings for management

### Finding 1. Events paid with denial have higher billed and paid amounts than events paid without denial

**Number.** From January to December 2025, in the main population (7,980,297 hospital stay events):

- Paid without denial: 3,763,396 events (47.2%). Mean billed amount R$ 13,201.88 (median R$ 4,396.39); mean paid amount R$ 8,942.94 (median R$ 3,843.87).
- Paid with denial: 3,082,585 events (38.6%). Mean billed amount R$ 26,452.82 (median R$ 8,620.04); mean paid amount R$ 17,861.44 (median R$ 7,207.71).
- In S1: paid without denial, 3,761,972 events, mean billed amount R$ 9,603.03 (median R$ 4,393.40); paid with denial, 3,080,171 events, mean billed amount R$ 20,026.22 (median R$ 8,610.13). The mean changes with the cut; the median barely changes.
- Outside both groups: 854,408 events (10.7%) with no denial and zero paid, and 279,908 events with a denial and zero paid.

**What cannot be concluded.** That a larger event is denied more because it is larger (a larger event has more items and more chances of any denial); what the reason for the denial was; that the paid amount equals the billed amount minus the denied amount (in the main population the denied amount corresponds to 29.0% of the difference between billed and paid; see section A); that "procedure" and "event" are the same thing, since the data measures hospital stays.

Reference: `results/tables/B_resumo_executivo.csv`, `B_grupos_glosa_pago.csv`; `analysis/11_B_glosa_eventos.py`. Figure: `results/figures/f2_pago_com_sem_glosa.png`.

*Note: TISS coverage is incomplete and varies by health plan operator; not a national estimate.*

### Finding 2. Four in ten events have some denial, but the typical denial is small

**Number.** In the main population, 3,362,493 of 7,980,297 events (42.1%) have some denial; in S1, 3,360,014 of 7,975,313 (42.1%). Among events with a denial and a positive billed amount, the median denied share is 4.7% of the event's billed amount; the 75th percentile is 17.7%; the 90th percentile is 51.6%.

- 916,719 events (27.3% of events with a denial) have a denial below 1% of the billed amount and add up to 0.3% of the denied amount.
- 202,035 events (6.0% of events with a denial) have a denial of 99% or more of the billed amount. They add up to 64.1% of the denied amount in the main population and 13.1% in S1. The concentration in the main population is not a general feature of denials: it depends on extreme-value events (finding 3).
- Requiring a denial of at least 1% of the billed amount reduces the rate by count from 42.1% to 30.6% (2,445,774 events in `D_taxas_por_cenario.csv`; `C_02b_sensibilidade_ge1pct.csv` counts 2,445,656, because it treats 118 events with billed amount less than or equal to zero and a positive denial differently) and barely changes the rate by value (12.4% to 12.3%).

**What cannot be concluded.** That a denial of a few reais is irrelevant to the hospital (the data only has the event's value); that the 1% cut is the right one (it is a sensitivity choice, not a definition); that denials of 99% or more are total refusals of legitimate charges (they may be unprocessed events, filling errors or items at an invalid scale that went undetected).

Reference: `B_taxas_glosa.csv`, `B_pct_glosado_quantis.csv`, `B_pct_glosado_faixas.csv`, `D_taxas_por_cenario.csv` (scenarios `principal_crit1pct`); `analysis/11_B_glosa_eventos.py`, `analysis/12_D_sensibilidade.py`.

*Note: TISS coverage is incomplete and varies by health plan operator; not a national estimate.*

### Finding 3. The denial rate by value is 6.6% to 7.2% when extreme-value events are cut, and 12.4% without a cut; by count, it is 42.1%

**Number.** In the 8,004,199 raw events, denials add up to R$ 457.6 billion over R$ 593.5 billion billed (a rate of 77.1%). Of that denied amount, R$ 438.4 billion comes from 23,902 events (0.3% of events) with an item at an invalid scale (R2), which add up to R$ 438.9 billion billed. With R2 removed, the rate by value is 12.4% (main population, no value cut).

**Sensitivity range to extreme-value cuts.** Excluding events with a billed amount above a threshold, the rate by value of the main population is 6.6% (threshold of R$ 250 thousand), 6.8% (R$ 500 thousand), 6.9% (R$ 1 million, S1, reference for the tables), 7.0% (R$ 2 million) and 7.2% (R$ 5 million); at R$ 10 million it rises to 7.4% (`D_limiares_informado.csv`). Applying the outlier rule of D (cut at the 99.9th percentile, R$ 588,603.95, and the other criteria), the rate is 6.8%. The range is therefore **6.6% to 7.2% for thresholds between R$ 250 thousand and R$ 5 million**, and S1 is not a floor: in the first half of the year, S1 (7.7%) is above the main population (6.6%).

**Why 12.4% is shown alongside, not instead.** 564 events in the main population have a billed amount of R$ 1 million or more and a denial of 99% or more of the billed amount. They add up to R$ 11.29 billion denied, or 59.0% of the denied amount in the main population (`D_eventos_ge1mi_glosa99.csv`). Profile: 97.2% are in the second half of the year (Sep, Oct and Nov: 69, 200 and 184 events); 54.1% are in the ID block 74139xxxxx, where 98.3% of events are R2; 491 belong to large Specialized Health Insurers ("Seguradora") and 70 to large Group Medicine operators ("Medicina de Grupo"). **Inference:** the profile is compatible with the same scale error as R2 (same concentration of modality, size, months and ID block), with an item ratio outside the 999 to 1,001 window. It is not proven. These events were not excluded because of their denial (that would be selection on the outcome); the number only describes their weight.

**ANS statement (about the previous edition).** In the forum of the hospital dataset on dados.gov.br, on 05/08/2026, ANS stated that it had identified inconsistencies in part of the financial information sent by some operators for 2025, "such as those observed in the variable VL_ITEM_EVENTO_INFORMADO" ("como os observados na variável VL_ITEM_EVENTO_INFORMADO"), and suggested applying filters to exclude out-of-pattern values (forum of the "Procedimentos Hospitalares por UF" dataset on dados.gov.br, https://dados.gov.br/dados/conjuntos-dados/procedimentos-hospitalares-por-uf). The answer refers to the release of 18/06/2026, not to the release of 09/11/2026 used here. **Inference:** the reported pattern (group medicine and insurers, October and November) matches what was measured. The origin of each event, however, cannot be determined with this data.

**About S1.** S1 and the R$ 1 million cut were defined after measuring data quality and seeing the rates (Amendments 1 and 3); they are not a pre-registration. The mitigation is that the rate varies little across thresholds from R$ 250 thousand to R$ 5 million.

**Rate by count.** It is 42.1% in the main population and in S1. It is not stable under every cut: 42.3% in the raw data, 46.9% in the panel scope, 30.6% with a denial of at least 1% of the billed amount, 43.2% and 41.1% in the two halves of the year (`q5_cenarios_taxa_glosa.csv`, `D_taxas_por_cenario.csv`).

**What cannot be concluded.** What the true rate is; that the scale error comes from the operator or from ANS at the source; that 6.6% to 7.2% is the correct rate (the value cut also removes plausible events, such as long stays, and the range only shows sensitivity to that cut); that the rate by count is immune to error. The 16.8% rate of the "panel scope" (only closed events without pre-established value) is not comparable to the main rate without that caveat.

Reference: `q5_cenarios_taxa_glosa.csv`, `q2_classes_escala.csv`, `q6_grandes_sem_sinal.csv`, `A_reconciliacao_total.csv`, `D_taxas_por_cenario.csv`, `D_limiares_informado.csv`, `D_eventos_ge1mi_glosa99.csv`; `analysis/01_qualidade_escala.py`, `analysis/10_A_reconciliacao.py`, `analysis/12_D_sensibilidade.py`. Figure: `results/figures/f1_qualidade_escala.png`.

*Note: TISS coverage is incomplete and varies by health plan operator; not a national estimate.*

### Finding 4. The ABC curve shows where the billed value is, not where the denial is; the top is made of consolidated groups, operator-specific codes and packages

**Number.** In the items of events with a denial (main population), the sum of the items' billed amounts is R$ 84.5 billion, across 36,919 keys (table and code). Four keys hold 61.0%: group 031 of table 63 (daily rates, fees and medical gases), 30.7%; group 029 (materials and OPME, i.e., orthotics, prosthetics and special materials), 15.0%; the operator's own table, 7.7%; group 030 (medicines), 7.6%. Table 63 as a whole (31 keys) accounts for 54.5% of the value (54.5% in S1), table 98 (operator packages) for 21.2% (16.1% in S1) and the operator's own table (00) for 7.7% (9.5% in S1). The first identifiable procedures (TUSS 22) appear from rank 6: hospital visit to an inpatient (R$ 1.03 billion, 1.2%). Without operator-specific codes, packages, pre-established value and table 63, R$ 14.0 billion remain, and class A then has 406 keys. In events without a denial, the four top keys add up to 37.9% of the value, with the same keys at the top; the composition by table, however, changes with S1 (table 98: 50.6% in the main population and 21.8% in S1; table 63: 32.6% and 51.7%; `C_06_por_tabela.csv`, `B_peso_tabela98_s1.csv`).

**What cannot be concluded.** That the item was denied (DET has no denial per item; every item of an event with a denial counts, even if the event's denial is tiny); that the top keys are the ones that generate the most denials; that table 63 says which procedure was performed (it is an aggregated group); that criterion 2 (the difference between billed and paid for the item) is a denial. Every comparison between "denied" and "not denied" is about exposure, not risk.

Reference: `C_01_classes.csv`, `C_02_top50.csv`, `C_03_tratamento_peso.csv`, `C_04_tratamento_efeito.csv`, `C_04b_top10_entram_saem.csv`, `C_06_por_tabela.csv`, `C_07a_S1_resumo.csv`; `analysis/20_C_abc.py`, `analysis/21_C_rotulos.py`. Figure: `results/figures/f4_abc_criterio1.png`.

*Note: TISS coverage is incomplete and varies by health plan operator; not a national estimate.*

### Finding 5. The open data does not allow tabulation by establishment type or by the provider's legal nature; ANS does not state the reason

**Number.** The open TISS data has no CNES, CNPJ, establishment type or legal nature of the provider (only municipality and state; the municipality is omitted in 3,158 events of the main population). Tabulation at provider level is therefore impossible. **Reason, as stated by ANS:** the rule for omitting the municipality (data dictionary) and the general premise of reducing the risk of re-identification through linkage in open data. No document consulted states the reason for omitting the provider, the establishment type or the legal nature. **Possible legal basis, not stated for this dataset:** Decreto 7.724/2012, art. 5º, § 2º, could support competitive confidentiality (information whose disclosure represents a competitive advantage), but ANS did not invoke it; the inventory of the PDA 2026-2028 (open data plan) flags the raw TISS base as "possui conteúdo sigiloso = SIM" (has confidential content = YES), without saying which fields or why. No specific legal prohibition was identified for establishment type or legal nature: a legal entity is not personal data under the LGPD. **Inference, to be confirmed with ANS:** it is a design and risk choice, since ANS itself publishes CNES, CNPJ and establishment name in other datasets.

**Secondary, weak result: ecological approximation.** Each event was linked to the CNES profile of the provider's municipality (CNES 202609, hospitals of type 05 and 07). Rate by value according to the predominant legal nature of the municipality's hospitals (main / S1; events; municipalities): business 15.0% / 7.4% (937,353; 60); non-profit 4.7% / 4.7% (114,542; 20); public 24.2% / 7.3% (22,603; 12); mixed 12.3% / 7.0% (6,193,757; 171); aggregate of municipalities with fewer than 4 hospitals 8.9% / 5.7% (706,930; 1,182). The public class drops from 24.2% to 7.3% when 7 events of R$ 1 million or more are removed; the non-profit class has 8 such events. In the version weighted by beds, the non-profit class has 44 municipalities and 419,079 events, and its margin in S1 over the aggregate is 5.4% versus 5.7%, with no statistical test.

**What cannot be concluded.** Anything about public, business or philanthropic hospitals: the rate is that of events in municipalities with that profile, and the event may have taken place in any establishment in the municipality; the CNES is from September 2026 and the events are from 2025; the classes are small and the reading is fragile; no establishment is identified.

Reference: `G_perfil_natureza.csv`, `G_perfil_natureza_leitos.csv`, `G_perfil_tipo.csv`, `G_cobertura_ligacao.csv`, `G_contagem_classes.csv`; `analysis/14_G_item5_cnes.py`; legal basis in `docs/legal-basis.md`.

*Note: TISS coverage is incomplete and varies by health plan operator; not a national estimate.*

**Note on the comparison with PDA 057.** It stayed in the body (section E), not among the five findings, for two reasons: it compares different units (TISS rate weighted by value versus the median and mean across operators of the panel, which has no denominator) and, in the second half of the year, the result depends on events of R$ 1 million or more outside R2 (inference: with the same profile as the 564 events of finding 3). It is a coherence check, not a result for decision-making.

---

## Answers to the request

**Reading of the request.** Items 1 to 4 were read as follows: (1) volume and (2) average ticket of claims paid without denial and paid with denial; (3) ABC curve of denied procedures; (4) ABC curve of non-denied procedures; (5) the same values by establishment type and legal nature. The data measures **hospital stay events**; procedures exist only in DET, with no denial per item. That is why 1 and 2 are in events, and 3 and 4 in items of events with and without a denial.

### Items 1 and 2. Volume and average ticket, paid without denial and with denial

Values in R$. Main and S1 side by side. Source: `B_resumo_executivo.csv`; script `analysis/11_B_glosa_eventos.py`.

| Group | Population | Events | % of events | Mean billed | Median billed | Mean paid | Median paid |
|---|---|---:|---:|---:|---:|---:|---:|
| Paid without denial | Main | 3,763,396 | 47.2% | 13,201.88 | 4,396.39 | 8,942.94 | 3,843.87 |
| Paid without denial | S1 | 3,761,972 | 47.2% | 9,603.03 | 4,393.40 | 8,892.89 | 3,844.31 |
| Paid with denial | Main | 3,082,585 | 38.6% | 26,452.82 | 8,620.04 | 17,861.44 | 7,207.71 |
| Paid with denial | S1 | 3,080,171 | 38.6% | 20,026.22 | 8,610.13 | 17,318.55 | 7,202.85 |
| All events | Main | 7,980,297 | 100.0% | 19,375.49 | 5,620.67 | 11,116.78 | 3,939.88 |
| All events | S1 | 7,975,313 | 100.0% | 13,531.19 | 5,615.21 | 10,883.45 | 3,939.52 |

Outside both groups (`B_grupos_glosa_pago.csv`, total, main): no denial and zero paid, 854,408 events (mean billed R$ 24,070.13); with denial and zero paid, 279,908 events (mean billed R$ 10,108.69).

Denied amount in the group with denial (main): R$ 19.1 billion across the 3,362,493 events with a denial, or R$ 5,689.91 per denied event on average; in the paid-with-denial group, R$ 18.1 billion (R$ 5,867.42 per event). In S1: R$ 7.5 billion and R$ 2,221.85 per denied event.

Volume in items (DET, main population, `C_00_populacao.csv`): 36,513,486 items in events with a denial and 28,557,737 items in events without a denial. The data does not say which of these items were denied.

By operator size and modality, rate by count and by value (main / S1), `B_taxas_glosa.csv`:

| Cut | Rate by count | Rate by value (main) | Rate by value (S1) |
|---|---:|---:|---:|
| Self-managed plans (Autogestão) | 51.6% | 9.0% | 8.9% |
| Medical cooperative (Cooperativa Médica) | 42.7% | 5.0% | 4.9% |
| Philanthropy (Filantropia) | 18.5% | 2.3% | 2.3% |
| Group medicine (Medicina de Grupo) | 36.6% | 10.9% | 8.7% |
| Specialized health insurer (Seguradora Especializada em Saúde) | 49.6% | 18.2% | 6.0% |
| Large size | 44.1% | 13.3% | 7.2% |
| Medium size | 35.6% | 5.8% | 5.5% |
| Small size | 32.7% | 5.8% | 5.8% |
| No beneficiaries | 20.3% | 4.7% | 4.7% |

By the provider's state (UF), the rate by value ranges from 5.4% (CE) to 46.7% (RR) in the main population, and from 4.6% (PI) to 13.3% (RR) in S1 (`B_taxas_glosa.csv`). The extremes of the main population are driven by few events (`D_taxa_por_uf_principal_s1.csv`): in RR, 1 event of R$ 1 million or more accounts for 82.5% of the state's denied amount (46.7% drops to 13.3% in S1); in TO, 9 events of R$ 1 million or more, and the largest of them accounts for 64.1% of the state's denied amount (17.2% drops to 7.1%). Figure: `results/figures/f3_taxa_porte_modalidade.png`.

**Limits.** Size and modality are groupings of operators, not operators; the numbers do not rank performance. Events with zero paid and no denial may be unpaid events, the operator's own network or pre-established value (hypothesis; the data does not distinguish). In S1 that group has 853,327 events, R$ 7.9 billion billed and a mean billed amount of R$ 9,306.27, versus R$ 20.6 billion and R$ 24,070.13 in the main population (`D_pago0_glosa0_s1.csv`).

*Note: TISS coverage is incomplete and varies by health plan operator; not a national estimate.*

### Items 3 and 4. ABC curve of items of denied and non-denied events

Item key: reference table plus procedure code. **Criterion 1 (exposure):** sum of the items' billed amounts, separately for events with a denial (item 3) and without a denial (item 4). Classes: A up to 80% of the cumulative value; B from 80% to 95%; C the rest. Source: `C_01_classes.csv`, `C_04_tratamento_efeito.csv`, `C_07a_S1_resumo.csv`; scripts `analysis/20_C_abc.py`, `analysis/21_C_rotulos.py`.

| Curve | Population | Value (R$) | Keys | Class A | Class B | Class C |
|---|---|---:|---:|---:|---:|---:|
| Events with denial | Main | 84.5 billion | 36,919 | 125 keys | 988 | 35,806 |
| Events with denial | S1 | 64.0 billion | 36,848 | 86 keys | 1,182 | 35,580 |
| Events without denial | Main | 70.3 billion | 37,696 | 165 keys | 906 | 36,625 |
| Events without denial | S1 | 44.1 billion | 37,668 | 103 keys | 1,512 | 36,053 |

Top keys in events with a denial, main population (`C_02_top50.csv`):

| Rank | Table and code | Label | Value (R$) | % of value |
|---:|---|---|---:|---:|
| 1 | 63 / 031 | Daily rates, fees and medical gases (group) | 25.96 billion | 30.7% |
| 2 | 63 / 029 | Materials and OPME (group) | 12.64 billion | 15.0% |
| 3 | 00 / own table | Code created by the operator | 6.53 billion | 7.7% |
| 4 | 63 / 030 | Medicines (group) | 6.45 billion | 7.6% |
| 5 | 98 / 64618366 | Operator package | 1.47 billion | 1.7% |
| 6 | 22 / 10102019 | Hospital visit (inpatient) | 1.03 billion | 1.2% |
| 7 | 22 / 10104020 | ICU intensivist care (12-hour shift) | 731.2 million | 0.9% |
| 8 | 98 / 64150330 | Operator package | 634.1 million | 0.8% |
| 9 | 22 / 31309054 | Caesarean section | 361.2 million | 0.4% |
| 10 | 98 / 84561866 | Operator package | 265.7 million | 0.3% |

Top keys in events without a denial, main population (`C_02_top50.csv`): 63/031, R$ 14.91 billion (21.2%); 63/029, R$ 4.35 billion (6.2%); own table, R$ 4.24 billion (6.0%); 63/030, R$ 3.11 billion (4.4%); then table 98 packages (R$ 1.04 billion, 1.5%, and less). The top four add up to 37.9% of the value.

Weight of what does not identify a procedure (`C_03_tratamento_peso.csv`, `C_06_por_tabela.csv`, billed amount in events with a denial; main / S1): table 63, 54.5% / 54.5%; table 98 (packages), 21.2% / 16.1%; own table (00), 7.7% / 9.5%; TUSS 22 (procedures), 14.8% / 17.6%; TUSS 20 (medicines), 1.7% / 2.1%; TUSS 19 (materials and OPME), 0.2% / 0.2%. Any of the four treatments (own table, tables 90 and 98, package, pre-established value) covers 29.1% of the value in the main population and 25.9% in S1. In events without a denial, table 98 goes from 50.6% (main) to 21.8% (S1) and table 63 from 32.6% to 51.7%.

Without these treatments, the curve changes: excluding own table, packages and pre-established value, class A has 10 keys; also removing table 63, R$ 14.0 billion remain in 13,904 keys and class A then has 406 keys (`C_04_tratamento_efeito.csv`). The largest identifiable procedures in that cut (`C_04b_top10_entram_saem.csv`): hospital visit (R$ 1.03 billion), ICU intensivist care (R$ 729.3 million), Caesarean section (R$ 360.7 million), flexible laser ureterorenolithotripsy (R$ 196.9 million) and percutaneous facet joint denervation (R$ 190.9 million).

**Criterion 2 (difference at item level), as a cross-check.** For items with a paid amount greater than zero, the positive sum of billed minus paid is R$ 18.7 billion across 43,176 keys; class A has 4 keys (78.5% of the value), the same four at the top of criterion 1 (63/031, 50.2%; 63/029, 14.2%; own table, 7.3%; 63/030, 6.8%). DET has the item's billed and paid amounts at the same level (totals), so the criterion is interpretable, but the difference may reflect price tables, negotiation, quantity or packages, and does not prove a denial.

**Limits.** DET has no denial per item: there is no ABC curve "of what was denied". The two curves look alike because the billed value concentrates in the same keys: 82 keys are class A in both (out of 125 and 165) and the rank correlation in the common keys is 0.82 (`C_05a_sobreposicao_A.csv`, `C_05b_spearman.csv`). In S1, the top changes little (the same 4 keys lead), but class A of criterion 2 goes from 4 to 65 keys (`C_07a_S1_resumo.csv`). Inference: the cut removes events with value heavily concentrated in table 63 (R$ 11.3 billion of billed amount in items of that table are in the excluded events, `C_07c_S1_excluidos_por_tabela.csv`). Figure: `results/figures/f4_abc_criterio1.png`.

*Note: TISS coverage is incomplete and varies by health plan operator; not a national estimate.*

### Item 5. Establishment type (CNES) and legal nature

**Short answer.** At provider level, it is not possible: CONS, DET and REM have no CNES, CNPJ, establishment type or legal nature. The data dictionary only has the provider's municipality and state, and omits the municipality when there was a single hospital provider in it during the year (3,158 events).

**Legal basis (details in `docs/legal-basis.md`).**

- *Stated by ANS:* the rule for omitting the municipality (data dictionary); that open data is processed to reduce the risk of re-identification through linkage (Open Data Plan 2021-2023); that the LGPD led to "adaptations" in the TISS dataset (ANS news item, without listing fields). No document consulted states the basis for omitting the provider, the operator, the establishment type or the legal nature.
- *Possible legal basis, not stated by ANS for this dataset:* LGPD, art. 12 (re-identification of beneficiaries in small cells); Decreto 7.724/2012, art. 5º, § 2º (information whose disclosure represents a competitive advantage; it is the provision that would best support competitive confidentiality, but ANS did not invoke it) and art. 6º, I (confidentiality provided by law); the inventory of the PDA 2026-2028 flags the raw TISS base as "conteúdo sigiloso = SIM" (confidential content = YES), without detailing fields. No specific legal prohibition was identified for establishment type or legal nature: a legal entity is not personal data (LGPD, art. 5º, I), and RN 501/2022 (art. 21; read in a secondary reproduction, not on the ANS website) requires operators to protect individually identifiable care data, without restricting provider data.
- *Design choice (inference, to be confirmed with ANS):* ANS itself publishes CNES, CNPJ, establishment name and operator in other datasets (Products and Hospital Providers, PDA 037). There is no common key with the open TISS data, so those datasets do not recover the provider of each event.
- *Path:* request for a new field through `dadosabertos@ans.gov.br` or in the public consultation planned in the PDA 2026-2028 (schedule for opening datasets; the 31/05/2027 target is for publishing the "Dados Consolidados do TISS" base, not for the consultation); a Freedom of Information request (LAI, art. 10), with the risk of refusal under Decreto 7.724, art. 13, III, and art. 5º, § 2º.
- *Not verified or only partly read:* the full PDA 2026-2028 (image-only PDF), Fala.BR, QUALISS, any LGPD opinion on the open TISS data, the 2024-2026 Plan and the 2024-2026 Monitoring Report, Lei 6.404 (not consulted) and Leis 9.656 and 9.961 (excerpts only).

**Ecological approximation (mandatory label: profile of the municipality, not of the hospital).** Each event of the main population was linked to the CNES 202609 profile of the provider's municipality (hospital = type 05 or 07; legal nature by the 1st digit of the legal nature code). Linkage coverage (`G_cobertura_ligacao.csv`): 7,975,185 events in 1,445 municipalities with a hospital in the CNES; 3,158 events with the municipality omitted by ANS; 1,954 events in 154 municipalities without a hospital in the CNES. Aggregated classes only; no municipality or establishment is identified.

By the predominant legal nature of the municipality's hospitals (≥ 2/3 of the hospitals), source `G_perfil_natureza.csv`. Mean billed amount: main / S1. The counts of events paid without and with denial are for the main population.

| Class | Municipalities | Events | Rate by value (main / S1) | Rate by count | Paid without denial: events; mean billed (R$) | Paid with denial: events; mean billed (R$) |
|---|---:|---:|---|---:|---|---|
| Predominantly business | 60 | 937,353 | 15.0% / 7.4% | 47.3% | 444,489; 8,351.49 / 6,969.07 | 419,085; 18,570.08 / 14,423.11 |
| Predominantly non-profit | 20 | 114,542 | 4.7% / 4.7% | 46.7% | 56,487; 9,071.35 / 9,071.35 | 51,915; 15,822.39 / 15,610.69 |
| Predominantly public | 12 | 22,603 | 24.2% / 7.3% | 49.2% | 8,508; 9,799.81 / 9,799.81 | 10,514; 26,112.12 / 17,922.64 |
| Mixed | 171 | 6,193,757 | 12.3% / 7.0% | 40.9% | 2,926,257; 14,762.91 / 10,346.61 | 2,306,591; 30,151.76 / 22,449.14 |
| Aggregate (fewer than 4 hospitals or rare profile) | 1,182 | 706,930 | 8.9% / 5.7% | 45.2% | 324,783; 6,635.02 / 6,618.29 | 292,554; 10,553.46 / 9,853.48 |

By the type of hospital in the municipality (`G_perfil_tipo.csv`): general hospitals only, 92 municipalities, 554,806 events, rate by value 13.0% / 6.0%, by count 39.4%; mixed types, 171 municipalities, 6,713,449 events, 12.5% / 7.0%, 42.0%. The "specialized only" class has no municipality with 4 or more hospitals; nothing was merged. The aggregate (8.9% / 5.7%) is identical in the three profile tables and is the sum of the classes 1 and 2 to 3 of the hospital count (832 and 350 municipalities; 160,835 and 546,095 events).

By the number of hospitals in the municipality (`G_contagem_classes.csv`), rate by value main / S1: 1 hospital (832 municipalities), 7.5% / 6.3%; 2 to 3 (350), 9.1% / 5.5%; 4 to 10 (204), 12.0% / 5.9%; more than 10 (59), 12.6% / 7.2%. With legal nature weighted by beds (`G_perfil_natureza_leitos.csv`), predominantly non-profit is 6.8% / 5.4% and predominantly public, 21.7% / 6.5%.

**Reading.** *Fact:* the class of municipalities where non-profit hospitals predominate has the lowest rate by value in the main population (4.7%) and in S1 (4.7%, versus 5.7% to 7.4% in the others); the difference does not exist in the rate by count (46.7% versus 40.9% to 49.2%). The public class goes from 24.2% to 7.3% when 7 events of R$ 1 million or more are removed (`n_eventos_ge1mi` in `G_perfil_natureza.csv`); the `n_eventos_ge1mi` columns of the `G_*` tables show how many events of that size each class has (business, 298; mixed, 4,622; aggregate, 49). *Inference:* the order between classes depends on how the billed amount is treated; only the low position of the non-profit class survives S1 (with beds, 5.4% versus 5.7% for the aggregate, a margin of 0.3 percentage points with no test). *Hypothesis, with no possible test:* the result reflects the mix of operators and services in each municipality, not the type of hospital. None of this supports saying that philanthropic hospitals suffer fewer denials.

*Note: TISS coverage is incomplete and varies by health plan operator; not a national estimate.*

---

## Analyses

### A. Reconciliation of billed, paid and denied amounts

**Fact.** In the main population, billed amounts add up to R$ 154.6 billion, paid amounts to R$ 88.7 billion and denied amounts to R$ 19.1 billion. The difference between billed and paid is R$ 65.9 billion; the denied amount corresponds to 29.0% of it (35.4% in S1). The residual (billed minus paid minus denied) is R$ 46.8 billion. 79.4% of events are "closed" in the sense of the PDA 057 technical sheet (paid plus denied at least billed minus R$ 1). In a cascade, each event in the first class that catches it: zero paid and zero denied, 854,408 events with R$ 20.6 billion of residual (44.0% of the total residual; in S1, 853,327 events and R$ 7.9 billion billed, `D_pago0_glosa0_s1.csv`: 1,081 events of R$ 1 million or more carry the difference); event with an item in a package, 1,626,975 events with R$ 22.9 billion (49.0%); paid greater than billed, 260,851 events with a negative residual of R$ 2.0 billion. The share of events with zero paid and zero denied ranges from 7.6% (August) to 12.7% (December) by month. Anomalies in the main population: 1,838 events with denied amount greater than billed; 312,798 with paid greater than billed; 46,432 with zero billed; none with negative denied or paid amounts.

**Inference.** Billed minus paid is not a denial: most of the difference is outside the denial field, and a large part concentrates in events with no payment and no denial and in events with packages. Any "loss" calculation using billed minus paid would overestimate denials.

**Hypothesis (not tested).** Events with zero paid and zero denied include charges not yet processed, the operator's own network with apportionment, and pre-established value; the data lacks the field that would distinguish them. Of these events, 47,805 are closed (billed amount of up to R$ 1), according to `A_cascata_total.csv`; the cross with pre-established value was not measured.

Reference: `A_reconciliacao_total.csv`, `A_cascata_total.csv`, `A_pago0_glosa0_por_mes.csv`, `A_anomalias_total.csv`, `A_reconciliacao_uf_mes.csv`, `A_cascata_uf_mes.csv`, `A_anomalias_por_mes.csv`; script `analysis/10_A_reconciliacao.py`.

*Note: TISS coverage is incomplete and varies by health plan operator; not a national estimate.*

### B. Events with and without denial

**Fact.** See findings 1 and 2 and items 1 and 2. The rate by value varies by modality (from 2.3% to 18.2% in the main population), by size and by state; in S1 the range across modalities narrows (from 2.3% to 8.9%). The rate by count ranges from 18.5% (Philanthropy) to 51.6% (Self-managed).

**Inference.** The difference between modalities by value is sensitive to the billed amount (Insurers drop from 18.2% to 6.0% in S1), and the difference by count is not. To compare groups, the rate by count is more stable; the rate by value requires reading S1 alongside.

**Hypothesis.** The higher rate by count in self-managed plans and insurers may reflect differences in review rules or in reporting coverage between operators; the data does not allow testing it.

Reference: `B_*.csv`; `analysis/11_B_glosa_eventos.py`.

*Note: TISS coverage is incomplete and varies by health plan operator; not a national estimate.*

### C. ABC curve of items

**Fact.** See finding 4 and items 3 and 4. The curve's population is 65,071,223 items in 7,980,297 events (R$ 154.8 billion billed in DET); 2,617,600 items have null billed and paid amounts and are left out; 126,540 items of R2 events are left out (`C_00_populacao.csv`). With a denial ≥ 1% of the event's billed amount (`C_02b_sensibilidade_ge1pct.csv`), class A goes from 125 to 61 keys, all of them already in class A of the main population.

**Inference.** The top of the curve reflects how charges reach TISS (consolidated groups of table 63, operator-specific codes and packages), not the nature of what was charged. The data does not say who aggregates the items (hospital or operator).

**Hypothesis.** A curve by procedure would only be possible with item detail in a unified table (TUSS 22) and denial per item; neither is in the open data.

Reference: `C_*.csv`; `analysis/20_C_abc.py`, `analysis/21_C_rotulos.py`.

*Note: TISS coverage is incomplete and varies by health plan operator; not a national estimate.*

### D. Sensitivity

**Fact.** Total rate by value (`D_taxas_por_cenario.csv`): main 12.4%; S1 6.9%; without outliers by the D rule 6.8% (7,902,798 events). Outlier cut: the 99.9th percentile of the billed amount is R$ 588,603.95; 77,499 events fall under at least one rule (R$ 49.2 billion billed and R$ 11.9 billion denied; `D_cortes_outliers.csv`). By half-year, the rate by value of the main population is 6.6% (January to June) and 17.0% (July to December); in S1 it is 7.7% and 6.2%; without outliers, 7.6% and 6.1%. The rate by count is 43.2% and 41.1% in the two halves.

**Inference.** The difference between halves in the main population comes from very large events, and disappears in the scenarios that remove them. The rate by count is stable between main and S1 (42.1%), but not under every cut (30.6% with a denial of at least 1% of the billed amount). Threshold sensitivity: 6.6% to 7.2% from R$ 250 thousand to R$ 5 million (`D_limiares_informado.csv`).

**Hypothesis.** The large events of the second half include value errors not detected by rule R1 (the 564 events of finding 3 have that profile); the data does not allow confirming it.

Reference: `D_cortes_outliers.csv`, `D_taxas_por_cenario.csv`, `D_grupos_por_cenario.csv`; `analysis/12_D_sensibilidade.py`.

*Note: TISS coverage is incomplete and varies by health plan operator; not a national estimate.*

### E. External coherence with PDA 057

**Fact.** PDA 057 (Claim Denial Indicators Panel, edition of 27/07/2026) publishes, by operator and half-year, only the initial and final denial percentages. Medical-hospital operators: 644 records in 2025-01 (January to June, under the adopted reading) and 638 in 2025-02. Median across operators of the initial denial: 2.6% and 2.3%; simple mean, 5.4% and 5.2%; final denial, median 2.5% and 2.3%, mean 5.2% and 5.0%. In TISS, the rate by value in the panel scope (main, no pre-established value, closed event) is 9.3% in the first half and 23.0% in the second; with S1, 8.8% and 7.2%. Specialized insurer: PDA has a simple mean initial denial of 6.9% (7 operators) and 24.1% (6 operators) in the two halves and a median of 4.7% and 5.9%; the TISS panel scope has 10.5% and 50.7% (S1: 8.5% and 5.6%) (`E_comparacao.csv`, `E_salto_2025_02_pda.csv`). R2 events are 91.4% of the raw billed amount of the Large/Insurer class in the second half (`E_tiss_r2_contexto.csv`).

**Inference.** The two measures differ in unit (rate weighted by value versus median and mean across operators), in scope (PDA includes claim forms of all types, the technical sheet does not restrict it to hospital care; open TISS covers hospital stays only) and in field (the TISS dictionary does not say whether the denial is initial or final). TISS (panel scope) is above the PDA initial median in 43 of the 46 cuts with values in both sources (total, size, modality and size by modality, in both halves); the remaining 3 add up to 6 operators in the PDA; with S1, TISS is above the median in 41 of 46 cuts, and the distance shrinks in 31 of 46 (`E_contagem_recortes.csv`). So the comparison neither validates nor refutes TISS.

**Hypothesis.** The jump in the insurers' simple mean in the PDA in the second half (from 6.9% to 24.1%, with 6 or 7 operators) may have an origin similar to the scale error in TISS; the PDA has no values and no operator identified in this study, so there is no way to check.

Reference: `E_pda057_estatisticas.csv`, `E_tiss_taxas.csv`, `E_comparacao.csv`, `E_diferencas_escopo.csv`, `E_mapeamento_porte_modalidade.csv`, `E_salto_2025_02_pda.csv`, `E_tiss_r2_contexto.csv`, `E_contagem_recortes.csv`; `analysis/13_E_pda057.py`. Figure: `results/figures/f5_tiss_vs_pda057.png`.

*Note: TISS coverage is incomplete and varies by health plan operator; not a national estimate.*

### G. Item 5: CNES profile of the municipality

**Fact, inference and hypothesis** are in item 5 above. Additional points: municipalities with a single hospital in the CNES appear in TISS with the municipality filled in (832 municipalities, class "1"), even though ANS omits the municipality when there is a single hospital provider. **Inference:** the CNES hospital count does not match the count of hospital providers in TISS (TISS includes any provider that sent an inpatient claim form, including non-hospitals); that is why the CNES profile describes the municipality, not the providers that performed the care. **Hypothesis:** the gap between CNES 202609 and the 2025 events changes the profile of some municipalities; it was not measured.

Reference: `G_cobertura_ligacao.csv`, `G_contagem_classes.csv`, `G_perfil_tipo.csv`, `G_perfil_natureza.csv`, `G_perfil_natureza_leitos.csv`, `G_cruzamento_tipo_x_natureza.csv`; `analysis/14_G_item5_cnes.py`. The list by municipality is not published in this repository; only aggregated classes, without names, are included.

*Note: TISS coverage is incomplete and varies by health plan operator; not a national estimate.*

### H. Clinical and contractual dimensions

**Fact.** Rate by value, main / S1 (`H_*.csv`): urgency/emergency admission 17.7% / 7.4%, elective 8.2% / 6.3%; no admission type information (32,119 events) 38.6% / 42.5%. Hospital admission regime (82.5% of events) 12.7% / 6.8%, day hospital 8.8% / 7.8%, home care 4.9% / 4.3%; no regime information (36,286 events) 35.8% / 39.0%. By ICD-10 chapter of the first diagnosis, in S1 the rate ranges from 5.1% (mental disorders) to 7.8% (musculoskeletal), excluding chapter XXII (1,009 events, 4.2%); by count, from 23.0% (mental disorders) to 49.8% (neoplasms). The main diagnosis is empty in 1,905,330 events (23.9%). REM remuneration model: single model 01 (6,104,402 events) 18.0% / 6.9%; mixed (909,776) 4.6% / 8.2%; no REM row (704,471) with a rate by count of 13.5%.

**Inference.** In categories with relevant volume, differences by value shrink in S1 (ICD-10 chapters from 5.1% to 7.8%; admission character from 6.3% to 7.4%; regime from 4.3% to 7.8%; admission type from 4.5% to 7.8%), except in the "no information" categories (about 39% to 43% in S1, with 32,119 to 36,286 events each). Differences by count between categories remain (for example, elective 38.7% and urgency 47.1% in the main population).

**Hypothesis.** Events without a REM row or without a diagnosis have fewer denials by count because they belong to operators that report fewer fields; the data does not allow testing it.

Reference: `H_carater_atendimento.csv`, `H_tipo_internacao.csv`, `H_regime_internacao.csv`, `H_capitulo_cid10.csv`, `H_mapa_capitulos_cid10.csv`, `H_modelo_remuneracao.csv`; `analysis/15_H_clinicas.py`.

*Note: TISS coverage is incomplete and varies by health plan operator; not a national estimate.*

### F. Outpatient

Not performed (see `docs/limitations.md`).

---

## Comparison with previous studies

**Scope note.** Indexes and summaries of previous studies available to the author were read (the list is not published). None measured what this study measures: none uses the open TISS data by event, none has an ABC curve of procedures with and without denial, and none uses the TISS data republished on 09/11/2026. The closest study (PDA 057 by operator, with SIB and CADOP) has a different unit (operator, medians, no weighted value). No numbers, conclusions or premises were imported from these studies. They served only to locate the URL of the PDA 057 technical sheet and to learn that the local copy of TISS predated the republication.

## Reproducibility and review

**Separate recalculation.** The ten headline numbers were recalculated from scratch from the converted data, in a separate script (`review/recalculate.py`), written only from the definitions in words, without reusing the analysis code and without consulting the tables or the data profile. The ten numbers cover: raw totals; R2; main and S1 rates; paid without denial and paid with denial (volume, mean, median); panel scope by half-year; 99.9th percentile; ABC curve by both criteria (sum, keys and top). **Zero divergence in the ten numbers.** One gap was found and closed: the panel scope combined with the S1 cut had not been calculated; it was added to `E_tiss_taxas.csv` (population `escopo_painel_s1`) and the recalculated value (8.8% and 7.2%) matches the table. The recalculation also measured that the sum of the paid amounts of DET items matches the event's paid amount in 8,004,196 of 8,004,199 events and that the sum of the items' billed amounts matches in 99.2% (61,864 events, 0.77%, diverge).

**Adversarial reading.** After the report, a reading designed to try to overturn the conclusions recalculated numbers in the parquet files (`review/adversarial/`; findings in `docs/adversarial-reading.md`). The numbers checked matched. The findings were: (high) the "range from 6.9% to 12.4%" did not hold, because the ceiling comes from 564 events with an R2 profile and S1 is not a floor; (medium) concentration of denials depending on those events, ANS statement omitted, S1 called a pre-registration when it was not, S1 missing for zero paid and zero denied and for the weight of packages, coverage note missing in blocks, extremes of RR and of the public class driven by few events, finding 5 with an inadequate title and inference status; (low) eleven localized items. They were corrected in this text, in `docs/limitations.md`, `docs/methodology.md` and `docs/summary.md`, with Amendment 3 in `docs/definitions.md` and the new tables `D_limiares_informado.csv`, `D_eventos_ge1mi_glosa99.csv`, `D_pago0_glosa0_s1.csv`, `D_taxa_por_uf_principal_s1.csv`, `B_peso_tabela98_s1.csv` and `E_contagem_recortes.csv`. Deviations left without their own amendment (G beds from `QT_EXIST`; admission regime in H; 1% denial criterion with 118 extra events in D) are recorded in Amendment 3.

**What the review does not cover.** The ten numbers of the separate recalculation and the recalculations of the adversarial reading (top, H admission character, zero paid and zero denied) are confirmed by a second calculation. There was no external peer review. G (item 5), H beyond admission character, D beyond main and S1, and the tables by state, size and modality did not have a complete separate recalculation. Checking the numbers in this text against the tables does not replace external validation.

**How to reproduce.** See `docs/methodology.md` and the README. Limits and reading risks: `docs/limitations.md`. Ten-line summary: `docs/summary.md`. Full review: `docs/review.md`. Figure captions: `docs/figure-captions.md`.
