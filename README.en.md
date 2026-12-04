# glosa-aberta

*An open, reproducible look at claim denials in Brazil's public TISS hospital data*

[Versão em português](README.md) (the Portuguese version prevails if the two differ)

An open, reproducible study of claim denials (*glosa*) in 8 million hospital stays from the public TISS data published by ANS, Brazil's national regulator of private health plans, with events from 2025.

**The question.** A hospital executive asked for five things about claim denials. The volume and the average ticket of claims paid without denial and of claims paid with denial. The ABC (Pareto) curve of denied procedures and of non-denied procedures. And the same numbers by the provider's establishment type and legal nature. This study answers that request with the public ANS data: TISS hospital segment, events from January to December 2025, 972 files republished on 09/11/2026 (9 November 2026), 8,004,199 hospital stays. It also shows what that data can and cannot answer.

![Denial rate by value under five treatments of the data](results/figures/f1_qualidade_escala.png)

*Figure 1 (labels in Portuguese). Without extreme values, the denial rate by value lies between 6.6% and 7.2%; with them, it reaches 12.4% (and 77.1% in the raw data). Bars: raw, panel scope, main population (without the 23,902 stays with a scale error), S1 (cut at R$ 1 million) and the range of cuts from R$ 250 thousand to R$ 5 million. Source: ANS, open TISS hospital data, republished on 09/11/2026. Full captions in [`docs/figure-captions.md`](docs/figure-captions.md).*

## Findings in 30 seconds

1. **In the raw data, the denial rate by value is 77.1%.** This is a data quality finding, not a rate.
2. **23,902 hospital stays (0.3%) have an item whose billed amount is about one thousand times the paid amount.** They account for R$ 438.4 billion of the R$ 457.6 billion denied. They were set aside, not corrected.
3. **Without them, 12.4%. With extreme-value cuts between R$ 250 thousand and R$ 5 million, 6.6% to 7.2%.** The range shows sensitivity to the cut, not the true rate. Within the 12.4%, 59.0% of the denied amount comes from 564 stays of R$ 1 million or more with denials of 99% or more. Their profile is compatible with the same scale error, but that is an inference, not proven.
4. **42.1% of hospital stays have some denial.** Among them, the median denial is 4.7% of the billed amount. 27.3% of them lose less than 1% and add up to 0.3% of the denied amount.
5. **The median billed amount is R$ 8,620 for stays paid with denial and R$ 4,396 for stays paid without denial.** This is a description, not a cause. It does not show that a claim is denied because it is larger.
6. **The data has no denial per item, no denial reason, no health plan operator, no provider and no claim origin.** So the ABC curve shows where the billed value is, not where the denial is. And the cut by establishment type exists only as a weak, secondary approximation through the municipality.

> **Note.** TISS coverage is incomplete and varies by health plan operator. Nothing here is a national estimate of denials, losses, or the performance of any operator, hospital or product. ANS flags the 2025 data as "under maintenance" on dados.gov.br, and it may be republished.

## What ANS says about this data

- In the forum of the "Procedimentos Hospitalares por UF" dataset on dados.gov.br, on 05/08/2026, ANS stated that part of the 2025 financial information sent by some operators is inconsistent, such as atypical values in `VL_ITEM_EVENTO_INFORMADO`, and suggested filtering out-of-pattern values. That answer refers to the 18/06/2026 release, not to the 09/11/2026 release used here. The reported pattern matches what was measured (inference).
- In the technical sheet of the Claim Denial Indicators Panel (PDA 057), ANS states that it does not receive the reason for denials.
- Freedom of Information (LAI) request to ANS: protocol 25072.075565/2026-75, filed on 18/11/2026, answer due by 08/12/2026. **In progress.** It asks for tabulations by claim origin, by procedure group and by establishment type, the legal basis for not identifying operators in the open TISS data, and confirmation that ANS does not receive the denial reason.

## How to reproduce

Requirements: Python 3.12, `make`, about 1 GB of download and memory for DuckDB (scripts use up to 12 GB; adjust with `GLOSA_DUCKDB_MEMORY`).

```bash
make setup             # creates .venv with pinned versions
make download-release  # downloads the parquet snapshot and PDA 057, checking SHA-256
make analyze figures   # writes results/tables and results/figures
make check-numbers     # checks the headline numbers against expected/numbers.json
```

The snapshot (GitHub Release v1.0.0) is the converted copy of the ANS files of 09/11/2026 and guarantees the same numbers. To start from the original ANS files, which may have changed, run `make download && make convert` instead of the second command. Analysis G (municipal CNES profile) and the TUSS labels need optional external files; without them, those steps are skipped with a message. Details in [`docs/methodology.md`](docs/methodology.md) and [`data/README.md`](data/README.md).

## How this study was done

The study was conducted by Leandro César, from the questions and definitions to the final review. The analysis was kept separate from the checking. The ten headline numbers were recalculated from scratch in a separate script ([`review/recalculate.py`](review/recalculate.py)), written without reusing the analysis code, and reached the same values. The report then went through an adversarial reading, designed to try to overturn its conclusions. It overturned a range previously proposed for the rate by value, and the text was corrected (record in [`docs/review.md`](docs/review.md)). There was no external peer review. The cut rules were defined after looking at the data and are not a pre-registration.

## What is here

| Path | Content |
|---|---|
| [`docs/report.md`](docs/report.md) | Full report: five findings, answers to the request and analyses A to H |
| [`docs/results.md`](docs/results.md) | Where each number comes from: table, script and check |
| [`docs/methodology.md`](docs/methodology.md) · [`docs/limitations.md`](docs/limitations.md) | Method, reproduction and reading limits |
| [`docs/review.md`](docs/review.md) · [`docs/adversarial-reading.md`](docs/adversarial-reading.md) | Separate recalculation, adversarial reading and re-runs |
| [`docs/definitions.md`](docs/definitions.md) · [`docs/data-dictionary.md`](docs/data-dictionary.md) · [`docs/legal-basis.md`](docs/legal-basis.md) | Definitions and amendments, data dictionary, legal basis for omitting provider and operator |
| `analysis/` · `scripts/` · `review/` | Analysis, collection and checking code |
| `results/tables/` · `results/figures/` | 62 CSV tables and 5 figures (labels in Portuguese) |
| `manifest/MANIFESTO.csv` · `expected/numbers.json` | Source files with SHA-256; headline numbers with tolerance |

No table is published by municipality, health plan or operator, and no provider is identified. Code, tables and column names are in Portuguese, as in the original study.

## How to cite

Use [`CITATION.cff`](CITATION.cff) (GitHub shows a "Cite this repository" button). As text:

> César, Leandro. *glosa-aberta: an open, reproducible look at claim denials in Brazil's public TISS hospital data*. Version 1.0.0, 2026. https://github.com/syneri-health/glosa-aberta. Data: ANS, TISS hospital segment, 2025 events, republished on 09/11/2026.

## Licenses

- Code: MIT ([`LICENSE`](LICENSE)).
- Derived tables and figures: CC BY 4.0, with attribution to ANS ([`LICENSE-DATA.md`](LICENSE-DATA.md)).
- Source data: ANS, published on dados.gov.br under Creative Commons Attribution.

## Contact

Questions and discrepancies via [issues](../../issues). To report a number that does not match, see [`CONTRIBUTING.md`](CONTRIBUTING.md).
