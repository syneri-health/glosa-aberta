# How to reproduce and how to cite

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

The snapshot (GitHub Release v1.0.0) is the converted copy of the ANS files of 09/11/2026 and guarantees the same numbers. To start from the original ANS files, which may have changed, run `make download && make convert` instead of the second command. Analysis G (municipal CNES profile) and the TUSS labels need optional external files; without them, those steps are skipped with a message. Details in [`docs/methodology.md`](methodology.md) and [`data/README.md`](https://github.com/syneri-health/glosa-aberta/blob/main/data/README.md).

Without installing anything: the notebook [`notebooks/consulta-rapida.ipynb`](https://github.com/syneri-health/glosa-aberta/blob/main/notebooks/consulta-rapida.ipynb) opens in [Colab](https://colab.research.google.com/github/syneri-health/glosa-aberta/blob/main/notebooks/consulta-rapida.ipynb), downloads about 840 MB of the snapshot (`cons.parquet` and `det.parquet`; the three parquet files add up to about 900 MB), checks SHA-256 and reproduces the Quick query.

## How to cite

Use [`CITATION.cff`](https://github.com/syneri-health/glosa-aberta/blob/main/CITATION.cff) (GitHub shows a "Cite this repository" button). Code and data have their own Zenodo DOIs:

- **Technical report** (article-style PDF in [`paper/`](https://github.com/syneri-health/glosa-aberta/blob/main/paper/glosa-aberta_relatorio-tecnico_v1.0.pdf)): reserved DOI [10.5281/zenodo.24810890](https://doi.org/10.5281/zenodo.24810890), which resolves once the record is published. It is the preferred way to cite the study.
- **Code** (all versions): [10.5281/zenodo.24808710](https://doi.org/10.5281/zenodo.24808710). Each version also has its own DOI; v1.0.2 is [10.5281/zenodo.24809768](https://doi.org/10.5281/zenodo.24809768).
- **Data** (parquet snapshot, v1.0.0): reserved DOI [10.5281/zenodo.24808940](https://doi.org/10.5281/zenodo.24808940), which resolves once the record is published. Until then, the snapshot is in [Release v1.0.0](https://github.com/syneri-health/glosa-aberta/releases/tag/v1.0.0).

As text:

> César L. O que 8 milhões de internações dizem sobre glosa: estudo descritivo e reprodutível com os dados abertos do TISS hospitalar (ANS, 2025). Technical report, version 1.0. São Paulo: Syneri; 2026. doi:10.5281/zenodo.24810890.

Code and data:

> César, Leandro. *glosa-aberta: an open, reproducible look at claim denials in Brazil's public TISS hospital data*. Version 1.0.2, 2026. Zenodo. https://doi.org/10.5281/zenodo.24808710. Data: César, Leandro. *glosa-aberta · snapshot dos dados do TISS hospitalar 2025 (ANS, republicação de 09/11/2026)*. Zenodo. https://doi.org/10.5281/zenodo.24808940. Original source: ANS, TISS hospital segment, 2025 events, republished on 09/11/2026.

## Licenses

- Code: MIT ([`LICENSE`](https://github.com/syneri-health/glosa-aberta/blob/main/LICENSE)).
- Derived tables and figures: CC BY 4.0, with attribution to ANS ([`LICENSE-DATA.md`](https://github.com/syneri-health/glosa-aberta/blob/main/LICENSE-DATA.md)).
- Source data: ANS, published on dados.gov.br under Creative Commons Attribution.

