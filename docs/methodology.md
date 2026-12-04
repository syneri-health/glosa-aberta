# Method and reproduction

*English translation of [`metodo.md`](metodo.md). If the two differ, the Portuguese version prevails.*

For anyone who wants to redo the study. Paths are relative to the repository root; the data live in `$GLOSA_DATA_DIR` (default `./data`), outside git. Results are in `results/tables/`; text in `docs/report.md`; limitations in `docs/limitations.md`.

## 1. Sources and versions

Full list, with URL, server date (Last-Modified), size and SHA-256, in `manifest/MANIFESTO.csv` (989 data rows).

| Source | Version used | How it enters |
|---|---|---|
| TISS open data, HOSPITAL 2025 (CONS, DET, REM), 27 states (UFs) by 12 months by 3 types | 972 zips, all with a server date of 09/11/2026 (22:46 GMT) | `scripts/download.py --source ans`, from `dadosabertos.ans.gov.br/FTP/PDA/TISS/HOSPITALAR/2025/<UF>/`; or the parquet snapshot of Release v1.0.0 (`--source release`) |
| TISS variable dictionary (from 2023) | `.ods` of 11/11/2026 (20,141 bytes) | `scripts/download.py --source ans`; reading in `docs/data-dictionary.md` |
| PDA 057, Claim Denial Indicators Panel | CSV and dictionary of 27/07/2026 | `scripts/download.py --source ans` (also in `make download-release`) |
| PDA 057 technical sheet | PDF from gov.br, downloaded on 18/11/2026 | `scripts/download.py --source ans`; reading in `docs/data-dictionary.md` |
| CNES, ST and LT, period 202609 | National parquet converted from the DATASUS FTP files (copy of 22/10/2026) | Optional, only for analysis G. Place in `$GLOSA_DATA_DIR/external/cnes/` (`ST_202609_brasil.parquet`, `LT_202609_brasil.parquet`). SHA-256 of the copy used is in the manifest |
| TUSS 22, TUSS 64 and "Other terminologies" (Demais terminologias), version 202609 | Official ANS package (TISS Standard, Representation of Health Concepts) | Optional, name label only (not used in any calculation). Place in `$GLOSA_DATA_DIR/external/tuss_202609/` |
| Domain tables of the TISS Standard 4.03.00 (tables 23, 41 and 57) | Transcription of `tissSimpleTypesV4_03_00.xsd` | In the repository, in `dictionary/tiss_dominio/`. Only labels for character, type and regime of hospitalization |

**Decision not to reuse.** An earlier local copy of TISS (22/10/2026) was not used: it is from a different edition (the TO 2025-12 CONS zip was 19,083 bytes and the server's was 38 KB) and its header had 24 columns, without `VL_EVENTO_INFORMADO`, `VL_EVENTO_PAGO` or `VL_EVENTO_GLOSA` (the 09/11/2026 edition has 27).

**CNES and TUSS.** The periods used (CNES 202609, TUSS 202609) have to be obtained from DATASUS and ANS; it was not verified whether older periods remain available. Without them, `make analyze` skips analysis G and the label column of the C tables, and the published tables for those parts stay as they are.

## 2. Collection

- `scripts/download.py --source ans` downloads the files listed in `manifest/MANIFESTO.csv` to `$GLOSA_DATA_DIR/ans/` (the path mirrors what follows `/FTP/PDA/`), with up to 3 attempts and 6 parallel downloads, and checks the SHA-256 of each one. ANS republishes and overwrites files: a different SHA-256 means a different edition.
- `scripts/download.py --source release` downloads the three parquets of the snapshot and checks them against `data/SHA256SUMS`. This is the path to reproduce exactly these numbers.
- `scripts/list_remote.py <saida.csv>` lists what is on the ANS server today (name, date and size from the index), to compare with the manifest.
- `scripts/grupos_tuss63.py <pasta>` extracts the code and name of the table 63 groups from TUSS 64 to `dictionary/grupos_tuss63.csv`. Label only.
- In the original study, the 18/11/2026 collection downloaded 980 of 980 files (972 zips, dictionaries and 5 PDA 057 CSVs).

## 3. Extraction

`scripts/extract.py` extracts each zip to `$GLOSA_DATA_DIR/extracted/` (1 CSV per zip; 972 members; about 6.4 GB) and records header, encoding and BOM in `$GLOSA_DATA_DIR/extracted/cabecalhos.csv`. Measured: UTF-8 without BOM, CRLF line endings, text in quotes, numbers without quotes, decimal comma. Header identical across all UFs and months per type: CONS 27 columns, DET 14, REM 3. Three files raised an encoding error in the 200 KB sample because it was cut in the middle of a character; `iconv` on the whole file confirmed UTF-8.

## 4. Schema, types and count proof

`scripts/convert.py` converts the 972 CSVs into three parquets (`cons.parquet`, `det.parquet`, `rem.parquet`, in `$GLOSA_DATA_DIR/parquet/`) with **strict** reading (no `ignore_errors`; any anomaly aborts). Extra provenance columns: `ARQ_UF`, `ARQ_ANOMES`, `ARQ_NOME` (name of the source file). The Release snapshot carries the same data without these three columns, which no analysis uses (`data/README.md`).

- `ID_EVENTO_ATENCAO_SAUDE` and `ID_PLANO`: BIGINT (measured before conversion: ID with exactly 10 numeric digits, `ID_PLANO` with 6 or 7).
- Monetary values: DECIMAL(18,2). **Measured exception:** `QT_ITEM_EVENTO_INFORMADO` and `QT_ITEM_EVENTO_PAGO` in the DET have up to 4 decimal places (11,034 and 8,289 rows with 3 or 4 places), hence DECIMAL(18,4). With 2 places there would be silent rounding.
- Empty text in quotes is read as NULL (checked: 0 empty strings in the parquet).
- **Count proof** (`CONTAGEM_ARQUIVOS.csv`, 972 rows, all OK): physical lines minus 1 of the CSV equal the parquet rows in each file; uniform line ending; file ending in LF. Totals: CONS 8,004,199, DET 67,815,363, REM 8,218,175 rows, equal in CSV and parquet. Sum of `VL_EVENTO_GLOSA` in the CSV read as text equals that of the parquet (R$ 457,556,211,170.37).

## 5. Profile

`scripts/profile.py` (optional, `make profile`) produces `PERFIL.md` and `perfil_*.csv` files in `$GLOSA_DATA_DIR/profile/`, outside the repository: rows by UF and month, nulls, zeros, negatives, minimums, maximums and sums per column, consistency between file name and content, duplicates, referential integrity, distributions. It neither removes nor interprets. Profile facts used: CONS with no repeated ID (8,004,199 distinct IDs, 0 repeated within or across files); DET with 374,909 surplus rows identical to another (not removed); CONS without REM, 704,472 events; 0 divergence between UF and month of the file and of the content; provider municipality empty in 3,159 rows (deliberate omission by ANS).

## 6. Quality and scope rules

Recorded in `docs/definitions.md`. The original text was written before the results of B to E; changes entered through a dated amendment (see the note on R2 and S1 below).

- **R1 (item at 1,000 times scale):** item with paid amount greater than zero and billed amount divided by paid amount between 999 and 1,001. Measured: 132,940 items with a ratio of the order of 10³, 84,284 exactly 1,000 times (`q1_razao_item_inf_pago.csv`).
- **R2 (event "billed amount not measurable"):** event with at least one R1 item. 23,902 events. Left out of numerator and denominator in B to H. Not corrected (dividing the billed amount by 1,000 does not recover the claim denial).
- **Main:** all events except R2 (7,980,297).
- **S1:** main minus events with billed amount greater than or equal to R$ 1,000,000 (7,975,313). The rule does not use the denied amount. Reported next to the main population in every result by value.
- **Closed (PDA 057 technical sheet):** `VL_EVENTO_PAGO + VL_EVENTO_GLOSA >= VL_EVENTO_INFORMADO - 1`, applied to the event (the sheet applies it to the claim form).
- **Note on R2 and S1.** Rules R1, R2 and S1 were defined by amendment after measuring data quality and seeing the top-level rates (Amendment 1 recorded about 1 minute after `q5_cenarios_taxa_glosa.csv`; Amendment 3 written after the results and the adversarial reading). They are not a strict pre-registration. Mitigation: threshold sensitivity (`D_limiares_informado.csv`: R$ 250 thousand, 500 thousand, 1 million, 2 million, 5 million, 10 million and no cutoff, by year and semester). Main reading of the rate by value: range 6.6% to 7.2% (R$ 250 thousand to R$ 5 million), S1 (6.9%) as reference and 12.4% without cutoff alongside. No exclusion is made by denied amount (selection on the outcome).
- **Panel scope (E):** main, `LG_VALOR_PREESTABELECIDO = 0` and closed. It reproduces only part of the sheet's scope (reimbursement, own network, direct supply and intermediary operator are not observable). The variant `escopo_painel_s1` adds the S1 cutoff.
- **Outliers (D):** billed amount above the 99.9th percentile (computed after removing R2, R$ 588,603.95, `quantile_cont`), or billed amount less than or equal to zero, or denied amount greater than billed, or paid amount greater than 2 times billed.
- **DET without value:** 2,618,714 rows (528,344 events) with billed and paid amounts null; left out of the ABC sum.
- **DET and CONS consistency (`q7_coerencia_det_cons.csv`):** sum of the items' billed amount equal to the event's in 99.2% of events; sum of paid amount, in 99.99996%; `VL_ITEM_PAGO_FORNECEDOR` is not added to the item's paid amount. Hence the item values are totals and criterion 2 of the ABC is interpretable.

## 7. Definitions and formulas by analysis

Notation: *inf* = `VL_EVENTO_INFORMADO` (billed amount); *pago* = `VL_EVENTO_PAGO` (paid amount); *glosa* = `VL_EVENTO_GLOSA` (denied amount).

- **Rate by value:** Σ glosa ÷ Σ inf in the cut. **Rate by count:** events with glosa > 0 ÷ events.
- **Groups:** paid without denial = glosa = 0 and pago > 0; paid with denial = glosa > 0 and pago > 0; other combinations reported separately (no event with negative glosa or pago).
- **Average ticket:** mean per event of inf (main) and of pago; median of both. Median with DuckDB's `median()` (continuous interpolation).
- **A, reconciliation:** residual = inf − pago − glosa; fraction of the difference that corresponds to the denied amount = glosa ÷ (inf − pago). Cascade of classes, each event in the first one that catches it: pago = 0 and glosa = 0; pre-established value; item with `IND_PACOTE = 1` in the DET; `VL_ITEM_PAGO_FORNECEDOR > 0`; pago > inf; remainder. In the raw data, class 0 (R2) comes first.
- **B, events:** cuts total, size, modality (`NM_MODALIDADE`) and provider UF; percentage denied = glosa ÷ inf among events with glosa and inf > 0; bands [0, 1%), [1%, 10%), [10%, 50%), [50%, 99%), 99% or more; events with inf less than or equal to zero and positive glosa on a separate line (118).
- **C, ABC curve:** key = (`CD_TABELA_REFERENCIA`, `CD_PROCEDIMENTO`). Criterion 1: Σ `VL_ITEM_EVENTO_INFORMADO` by key, separately for items of events with denial and without denial. Criterion 2: for items with item paid amount > 0, d = item billed amount − item paid amount; Σ max(d, 0) (curve) and net Σ d are reported. Descending order of value, ties broken by table and code; class A = keys with cumulative percentage (inclusive) less than or equal to 80%, B up to 95%, C the rest (the key that crosses 80% goes into B). Scenarios: main, `sem_tratamento` (without `IND_TABELA_PROPRIA = 1`, tables 90 and 98, `IND_PACOTE = 1` and events with pre-established value), `sem_trat_sem63` (same and without table 63) and S1. Sensitivity `c1_com_ge1pct` (event with denial of 1% or more). Overlap of class A keys and Spearman rank correlation on the common keys.
- **D, sensitivity:** scenarios main, S1, without outliers, each by semester (2025-01 to 06 and 2025-07 to 12) and with the criterion "event with denial" replaced by glosa ≥ 1% of inf (`crit1pct`). Differences in percentage points against the year's main and against the scenario's base.
- **E, PDA 057:** periods 2025-01 and 2025-02 (read as the semesters January to June and July to December; the sheet does not define the reference date), segmentation "Operadora Médico-Hospitalar". PDA statistic: median, simple mean and quartiles across health plan operators, in percentage points as published (value "-" treated as invalid; none found in 2025 medical-hospital). TISS: weighted rate in the populations panel scope, panel scope S1, main, main without pre-established value and S1. Mapping of size and modality in `E_mapeamento_porte_modalidade.csv` (PDA size "Não Informado" without equivalent; TISS "SEM BENEFICIÁRIOS" without equivalent in the PDA).
- **G, item 5:** event linked to the provider's municipality (`CD_MUNICIPIO_PRESTADOR`, 6-digit IBGE) and to the profile of the municipality's hospitals in CNES ST 202609 (hospital = `TP_UNID` 05 or 07; nature by the 1st digit of `NAT_JUR`: 1 public, 2 business, 3 non-profit). Beds = Σ `QT_EXIST` of LT 202609 (the ST field `LEITHOSP` is a 0 or 1 indicator, not a count: deviation recorded). Profile only among municipalities with 4 or more hospitals; predominant nature when 2/3 or more of the hospitals belong to one group, otherwise mixed. Universe: municipalities with a hospital 05 or 07 and at least one event of the main population. Publication rule: no row per municipality; a class with fewer than 4 municipalities is merged into the aggregate; municipality-level list only in `$GLOSA_DATA_DIR/internal/`, outside the repository (not published).
- **H, clinical dimensions:** character of care, type and regime of hospitalization, ICD-10 chapter of the first diagnosis (3-character prefix; map in `H_mapa_capitulos_cid10.csv`) and REM remuneration model (single per code, mixed, without REM). The REM only classifies the event; the values come from the CONS, never added after a join.

## 8. Execution order

Run from the repository root. The `Makefile` chains everything; each target has a short comment in the file itself.

| Order | Command | Does | Main output |
|---:|---|---|---|
| 1 | `scripts/download.py --source ans` or `--source release` | Download with SHA-256 check | `$GLOSA_DATA_DIR/ans/` or `$GLOSA_DATA_DIR/parquet/` |
| 2 | `scripts/extract.py` | Extraction (not needed with the snapshot) | `$GLOSA_DATA_DIR/extracted/` |
| 3 | `scripts/convert.py` | CSV to parquet with count proof (not needed with the snapshot) | `$GLOSA_DATA_DIR/parquet/` |
| 4 | `scripts/profile.py` | Descriptive profile (optional) | `$GLOSA_DATA_DIR/profile/` |
| 5 | `analysis/01_qualidade_escala.py` | R1, R2, closed | `$GLOSA_DATA_DIR/derived/flags_evento.parquet`, `q1` to `q7` |
| 6 | `analysis/10_A_reconciliacao.py` | Analysis A | `A_*.csv` |
| 7 | `analysis/11_B_glosa_eventos.py` | Analysis B | `B_*.csv` |
| 8 | `analysis/12_D_sensibilidade.py` | Analysis D | `D_*.csv` |
| 9 | `analysis/13_E_pda057.py` | Analysis E (needs PDA 057) | `E_*.csv` |
| 10 | `analysis/14_G_item5_cnes.py` | Item 5 (G; needs CNES, optional) | `G_*.csv`; the municipality list goes to `$GLOSA_DATA_DIR/internal/` and is not published |
| 11 | `analysis/15_H_clinicas.py` | Analysis H | `H_*.csv` |
| 12 | `analysis/16_D_limiares.py` | Billed-amount thresholds, events of R$ 1 million or more, rate by UF, zero paid and zero denied in S1, weight of table 98 in S1 | `D_limiares_informado.csv`, `D_eventos_ge1mi_glosa99.csv`, `D_taxa_por_uf_principal_s1.csv`, `D_pago0_glosa0_s1.csv`, `B_peso_tabela98_s1.csv` |
| 13 | `analysis/20_C_abc.py` | Analysis C | `C_*.csv` |
| 14 | `analysis/21_C_rotulos.py` | TUSS labels in the C tables (needs TUSS, optional) | `rotulo` column |
| 15 | `analysis/30_figuras.py` | Figures F1 to F5 | `results/figures/f*.png` |
| 16 | `scripts/check_numbers.py --recalculate` | Checks the main numbers (table, separate recalculation and text) | terminal output |

Dependencies: scripts 6 to 13 read `flags_evento.parquet` (script 5); 14 depends on 13; 15 reads only the CSVs in `results/tables/`. The separate recalculation (`review/recalculate.py`) and the adversarial reading (`review/adversarial/`) are not part of the analysis chain; the first is called by `make check-numbers`.

Environment variables: `GLOSA_DATA_DIR` (data; default `./data`), `GLOSA_PARQUET_DIR` (parquets; default `$GLOSA_DATA_DIR/parquet`), `GLOSA_TABLES_DIR` and `GLOSA_FIGURES_DIR` (outputs; default `results/`), `GLOSA_DUCKDB_MEMORY` and `GLOSA_DUCKDB_THREADS` (DuckDB limits; default of each script: 7 GB and 6 threads in most). With `GLOSA_TABLES_DIR` pointing to another folder, `scripts/compare_tables.py results/tables <pasta>` compares a rerun with the published tables, by value.

## 9. Environment of the original study

Python 3.12.3, DuckDB 1.5.2, pandas 2.3.3 (checked on 18/11/2026). Linux system with local disk; analysis scripts with a DuckDB memory limit of 7 GB and 6 threads (scripts 10 to 13 previously ran with 10 GB and 8 threads, and the limit was lowered afterwards without rerunning; the numbers do not depend on this parameter). Figures with matplotlib.

Environment pinned in this repository: `requirements.txt` (DuckDB 1.5.2, pandas 2.3.3, NumPy 2.4.4, Matplotlib 3.11.2, openpyxl 3.1.5) and Python 3.12.

## 10. Time

In the original study (18/11/2026): collection of 980 files in about 1 minute; conversion to parquet in about 2.5 minutes; profile in about 2.5 minutes; ABC curve in about 25 seconds and labels in about 90 seconds. A complete sequential rerun, from zip extraction to figures, without download, took about 5.5 minutes. Times measured in this repository are in `docs/review.md`.

## 11. How to run everything again

1. `make setup` (creates `.venv` with the pinned versions).
2. Exact reproduction: `make download-release`. From ANS (may have changed): `make download && make convert`.
3. `make analyze figures` and `make check-numbers`.
4. Check: `CONTAGEM_ARQUIVOS.csv` with 972 rows OK (ANS path only); totals of CONS, DET and REM equal to those in section 4; `q2_classes_escala.csv` with 23,902 R2 events; `make check-numbers` with no failure.
5. If the ANS server has republished the files, the numbers change: `make verify-hashes` points out the files with a SHA-256 different from the manifest.
6. Without CNES and TUSS in `$GLOSA_DATA_DIR/external/`, analyses G and the labels are skipped with a warning.

Reproduction note: no row is deduplicated at any stage; the 374,909 surplus identical DET rows remain in the ABC curve.
