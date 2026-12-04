# glosa-aberta

*An open, reproducible look at claim denials in Brazil's public TISS hospital data*

[![CI](https://github.com/syneri-health/glosa-aberta/actions/workflows/ci.yml/badge.svg)](https://github.com/syneri-health/glosa-aberta/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/syneri-health/glosa-aberta)](https://github.com/syneri-health/glosa-aberta/releases)
[![Code: MIT](https://img.shields.io/badge/code-MIT-blue)](LICENSE)
[![Data: CC BY 4.0](https://img.shields.io/badge/data-CC%20BY%204.0-lightgrey)](LICENSE-DATA.md)
[![Python 3.12](https://img.shields.io/badge/python-3.12-blue)](requirements.txt)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24808710.svg)](https://doi.org/10.5281/zenodo.24808710)
[![Technical report](https://img.shields.io/badge/technical%20report-10.5281%2Fzenodo.24810890-011E48)](https://doi.org/10.5281/zenodo.24810890)
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/syneri-health/glosa-aberta/blob/main/notebooks/consulta-rapida.ipynb)

[Versão em português](README.md) (the Portuguese version prevails if the two differ) · [Documentation site](https://syneri-health.github.io/glosa-aberta/en/) · Read the article that accompanies the study: [Artigo no LinkedIn](https://www.linkedin.com/pulse/o-que-8-milh%C3%B5es-de-interna%C3%A7%C3%B5es-dizem-sobre-glosa-e-n%C3%A3o-leandro-c%C3%A9sar-qjhnf) (in Portuguese)

![Bar chart (in Portuguese): the denial rate by value is 77.1% in the raw data, 12.4% without the 23,902 hospital stays (0.3%) with some item billed at about one thousand times the paid amount, 6.9% also without stays of R$ 1 million or more, and 6.6% to 7.2% with cuts between R$ 250 thousand and R$ 5 million](results/figures/destaque_taxa-depende-do-tratamento.png)

*The denial rate depends on how the data is treated. Denied amount divided by billed amount, 2025 hospital stays in the open TISS data. The 6.6% to 7.2% range shows sensitivity to the cut, not the true rate. Source: ANS, open TISS hospital data, files of 09/11/2026; 8,004,199 hospital stays with events from January to December 2025. Cuts defined after looking at the data. TISS coverage is incomplete; not a national estimate.*

An open, reproducible study of claim denials (*glosa*) in 8 million hospital stays from the public TISS data published by ANS, Brazil's national regulator of private health plans, with events from 2025.

## Contents

[Start here](#start-here) · [The question](#the-question) · [Findings in 30 seconds](#findings-in-30-seconds) · [What ANS says](#what-ans-says-about-this-data) · [Quick query](#quick-query) · [How to reproduce](#how-to-reproduce) · [How this study was done](#how-this-study-was-done) · [What is here](#what-is-here) · [How to cite](#how-to-cite) · [Licenses](#licenses) · [Contact](#contact)

## Start here

- **Manager, 5 minutes.** Read the [findings in 30 seconds](#findings-in-30-seconds), the coverage note right below them and the [reading limits](docs/limitations.md).
- **Data scientist.** [Reproduce](#how-to-reproduce) with four commands, check the numbers with `make check-numbers` (each one's origin in [`docs/results.md`](docs/results.md)) and, if something does not match, open a [number discrepancy](../../issues/new?template=divergencia-de-numero.yml).
- **Researcher or journalist.** See [how to cite](#how-to-cite) and what the study [does not allow concluding](docs/limitations.md). The [full report](docs/report.md) states, for each finding, what cannot be concluded.

## The question

A hospital executive asked for five things about claim denials. The volume and the average ticket of claims paid without denial and of claims paid with denial. The ABC (Pareto) curve of denied procedures and of non-denied procedures. And the same numbers by the provider's establishment type and legal nature. This study answers that request with the public ANS data: TISS hospital segment, events from January to December 2025, 972 files republished on 09/11/2026 (9 November 2026), 8,004,199 hospital stays. It also shows what that data can and cannot answer.

## Findings in 30 seconds

1. **In the raw data, the denial rate by value is 77.1%.** This is a data quality finding, not a rate.
2. **23,902 hospital stays (0.3%) with some item billed at about one thousand times the paid amount.** They account for R$ 438.4 billion of the R$ 457.6 billion denied. They were set aside, not corrected.
3. **Without them, 12.4%. With extreme-value cuts between R$ 250 thousand and R$ 5 million, 6.6% to 7.2%.** The range shows sensitivity to the cut, not the true rate. Within the 12.4%, 59.0% of the denied amount comes from 564 stays of R$ 1 million or more with denials of 99% or more. Their profile is compatible with the same scale error, but that is an inference, not proven.
4. **42.1% of hospital stays have some denial.** Among them, the median denial is 4.7% of the billed amount. 27.3% of them lose less than 1% and add up to 0.3% of the denied amount.
5. **The median billed amount is R$ 8,620 for stays paid with denial and R$ 4,396 for stays paid without denial.** This is a description, not a cause. It does not show that a claim is denied because it is larger.
6. **The data has no denial per item, no denial reason, no health plan operator, no provider and no claim origin.** So the ABC curve shows where the billed value is, not where the denial is. And the cut by establishment type exists only as a weak, secondary approximation through the municipality.

> **Note.** TISS coverage is incomplete and varies by health plan operator. Nothing here is a national estimate of denials, losses, or the performance of any operator, hospital or product. ANS flags the 2025 data as "under maintenance" on dados.gov.br, and it may be republished.

![Denial rate by value under five treatments of the data](results/figures/f1_qualidade_escala.png)

*Figure 1 (detail by data treatment; labels in Portuguese). Without extreme values, the denial rate by value lies between 6.6% and 7.2%; with them, it reaches 12.4% (and 77.1% in the raw data). Bars: raw, panel scope, main population (without the 23,902 hospital stays (0.3%) with some item billed at about one thousand times the paid amount), S1 (cut at R$ 1 million) and the range of cuts from R$ 250 thousand to R$ 5 million. Source: ANS, open TISS hospital data, republished on 09/11/2026. Full captions in [`docs/figure-captions.md`](docs/figure-captions.md).*

## What ANS says about this data

- In the forum of the "Procedimentos Hospitalares por UF" dataset on dados.gov.br, on 05/08/2026, ANS stated that part of the 2025 financial information sent by some operators is inconsistent, such as atypical values in `VL_ITEM_EVENTO_INFORMADO`, and suggested filtering out-of-pattern values. That answer refers to the 18/06/2026 release, not to the 09/11/2026 release used here. The reported pattern matches what was measured (inference).
- In the technical sheet of the Claim Denial Indicators Panel (PDA 057), ANS states that it does not receive the reason for denials.
- Freedom of Information (LAI) request to ANS: protocol 25072.075565/2026-75, filed on 18/11/2026: **in progress as of 04/12/2026, ANS answer due by 08/12/2026.** It asks for tabulations by claim origin, by procedure group and by establishment type, the legal basis for not identifying operators in the open TISS data, and confirmation that ANS does not receive the denial reason.

## Quick query

The DuckDB SQL below reads the parquet files straight from Release v1.0.0 and reproduces the total number of stays and the three rates, using the same separation rule as the study. It takes two steps, because the rule uses the items (`det.parquet`). Run on 03/12/2026: `8004199 | 77.1 | 12.4 | 6.9`.

```sql
INSTALL httpfs; LOAD httpfs;

-- Step 1. Stays with any item whose billed amount is 999 to 1,001 times the paid amount (the study's R2 rule).
CREATE TABLE r2 AS
SELECT DISTINCT ID_EVENTO_ATENCAO_SAUDE AS id
FROM 'https://github.com/syneri-health/glosa-aberta/releases/download/v1.0.0/det.parquet'
WHERE VL_ITEM_EVENTO_PAGO > 0
  AND VL_ITEM_EVENTO_INFORMADO / VL_ITEM_EVENTO_PAGO BETWEEN 999 AND 1001;

-- Step 2. Total stays and the three denial rates by value (denied / billed amount).
SELECT
  count(*) AS internacoes,
  round(100 * sum(glosa) / sum(inf), 1) AS taxa_bruto,
  round(100 * sum(glosa) FILTER (WHERE NOT escala) / sum(inf) FILTER (WHERE NOT escala), 1) AS taxa_sem_escala,
  round(100 * sum(glosa) FILTER (WHERE NOT escala AND inf < 1000000)
            / sum(inf)   FILTER (WHERE NOT escala AND inf < 1000000), 1) AS taxa_corte_1mi
FROM (
  SELECT VL_EVENTO_INFORMADO AS inf, VL_EVENTO_GLOSA AS glosa,
         ID_EVENTO_ATENCAO_SAUDE IN (SELECT id FROM r2) AS escala
  FROM 'https://github.com/syneri-health/glosa-aberta/releases/download/v1.0.0/cons.parquet'
);
```

The result is 8,004,199 stays and rates of 77.1% (raw), 12.4% (without the 23,902 hospital stays (0.3%) with some item billed at about one thousand times the paid amount) and 6.9% (with the R$ 1 million cut). With the files already downloaded (`make download-release`), replace the URLs with `data/parquet/det.parquet` and `data/parquet/cons.parquet`.

## How to reproduce

Requirements: Python 3.12, `make`, about 1 GB of download and memory for DuckDB (scripts use up to 12 GB; adjust with `GLOSA_DUCKDB_MEMORY`).

```bash
make setup             # creates .venv with pinned versions
make download-release  # downloads the parquet snapshot and PDA 057, checking SHA-256
make analyze figures   # writes results/tables and results/figures
make check-numbers     # checks the headline numbers against expected/numbers.json
```

The snapshot (GitHub Release v1.0.0) is the converted copy of the ANS files of 09/11/2026 and guarantees the same numbers. To start from the original ANS files, which may have changed, run `make download && make convert` instead of the second command. Analysis G (municipal CNES profile) and the TUSS labels need optional external files; without them, those steps are skipped with a message. Details in [`docs/methodology.md`](docs/methodology.md) and [`data/README.md`](data/README.md).

Without installing anything: the notebook [`notebooks/consulta-rapida.ipynb`](notebooks/consulta-rapida.ipynb) opens in [Colab](https://colab.research.google.com/github/syneri-health/glosa-aberta/blob/main/notebooks/consulta-rapida.ipynb), downloads about 840 MB of the snapshot (`cons.parquet` and `det.parquet`; the three parquet files add up to about 900 MB), checks SHA-256 and reproduces the Quick query.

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
| `results/tables/` · `results/figures/` | 62 CSV tables, 5 study figures and the headline figure (labels in Portuguese) |
| [`paper/glosa-aberta_relatorio-tecnico_v1.0.pdf`](paper/glosa-aberta_relatorio-tecnico_v1.0.pdf) | Technical report PDF (12 pages, in Portuguese), with the Typst source |
| [`notebooks/consulta-rapida.ipynb`](notebooks/consulta-rapida.ipynb) | Notebook (in Portuguese) that downloads the snapshot and reproduces the Quick query |
| `manifest/MANIFESTO.csv` · `expected/numbers.json` | Source files with SHA-256; headline numbers with tolerance |

No table is published by municipality, health plan or operator, and no provider is identified. Code, tables and column names are in Portuguese, as in the original study.

## How to cite

Use [`CITATION.cff`](CITATION.cff) (GitHub shows a "Cite this repository" button). Code and data have their own Zenodo DOIs:

- **Technical report** (article-style PDF in [`paper/`](paper/glosa-aberta_relatorio-tecnico_v1.0.pdf)): DOI [10.5281/zenodo.24810890](https://doi.org/10.5281/zenodo.24810890). It is the preferred way to cite the study.
- **Code** (all versions): [10.5281/zenodo.24808710](https://doi.org/10.5281/zenodo.24808710). Each version also has its own DOI; v1.0.2 is [10.5281/zenodo.24809768](https://doi.org/10.5281/zenodo.24809768).
- **Data** (parquet snapshot, v1.0.0): DOI [10.5281/zenodo.24808940](https://doi.org/10.5281/zenodo.24808940). The same snapshot is also in [Release v1.0.0](https://github.com/syneri-health/glosa-aberta/releases/tag/v1.0.0).

As text:

> César L. O que 8 milhões de internações dizem sobre glosa: estudo descritivo e reprodutível com os dados abertos do TISS hospitalar (ANS, 2025). Technical report, version 1.0. São Paulo: Syneri; 2026. doi:10.5281/zenodo.24810890.

Code and data:

> César, Leandro. *glosa-aberta: an open, reproducible look at claim denials in Brazil's public TISS hospital data*. Version 1.0.2, 2026. Zenodo. https://doi.org/10.5281/zenodo.24808710. Data: César, Leandro. *glosa-aberta · snapshot dos dados do TISS hospitalar 2025 (ANS, republicação de 09/11/2026)*. Zenodo. https://doi.org/10.5281/zenodo.24808940. Original source: ANS, TISS hospital segment, 2025 events, republished on 09/11/2026.

## Licenses

- Code: MIT ([`LICENSE`](LICENSE)).
- Derived tables and figures: CC BY 4.0, with attribution to ANS ([`LICENSE-DATA.md`](LICENSE-DATA.md)).
- Source data: ANS, published on dados.gov.br under Creative Commons Attribution.

## Contact

Questions and discrepancies via [issues](../../issues/new/choose), with forms for number discrepancies and method questions. To report a number that does not match, see [`CONTRIBUTING.md`](CONTRIBUTING.md). Security or sensitive-data issues go through private reporting ([`SECURITY.md`](SECURITY.md)). Code of conduct: [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md).
