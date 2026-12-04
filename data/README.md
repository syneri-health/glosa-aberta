# Dados: snapshot dos parquets (Release v1.0.0)

Esta pasta recebe os dados quando você roda `make download-release` ou `make download`. Os dados não ficam no git; só este README e `SHA256SUMS`.

## O que é o snapshot

Três parquets com a conversão integral dos 972 arquivos CSV do TISS hospitalar 2025 da ANS, edição com data de servidor de 09/11/2026 (22:46 GMT). Cada arquivo de origem está listado em `manifest/MANIFESTO.csv`, com URL, data do servidor, tamanho e SHA-256.

| Arquivo | Conteúdo | Linhas | Tamanho |
|---|---|---:|---:|
| `cons.parquet` | Um evento de internação por linha (`*_HOSP_CONS.csv`) | 8.004.199 | 151.480.429 bytes |
| `det.parquet` | Itens dos eventos (`*_HOSP_DET.csv`) | 67.815.363 | 685.538.318 bytes |
| `rem.parquet` | Modelo de remuneração por evento (`*_HOSP_REM.csv`) | 8.218.175 | 55.414.704 bytes |

SHA-256 de cada arquivo em [`SHA256SUMS`](SHA256SUMS). Compressão zstd.

**Por que existe.** A ANS republica e sobrescreve os arquivos: a edição de 22/10/2026 foi substituída pela de 09/11/2026, e os dados de 2025 estão marcados como "em manutenção". Sem o snapshot, ninguém reproduz exatamente estes números depois de uma nova republicação.

## Como foi gerado

`scripts/convert.py` leu os CSV com leitura estrita e prova de contagem arquivo a arquivo (linhas do CSV iguais às do parquet em 972 de 972 arquivos). Os tipos estão em `docs/dicionario.md`. Nenhuma linha foi removida, deduplicada ou corrigida, e nenhum valor foi alterado.

A única diferença em relação à saída de `make convert` é que o snapshot não traz as três colunas de proveniência acrescentadas na conversão (`ARQ_UF`, `ARQ_ANOMES`, `ARQ_NOME`, tiradas do nome do arquivo de origem). Elas não existem no CSV da ANS e nenhuma análise as usa. As colunas e a ordem são as do CSV publicado pela ANS.

## Colunas com município e plano

`CD_MUNICIPIO_BENEFICIARIO`, `CD_MUNICIPIO_PRESTADOR` (código IBGE de 6 dígitos) e `ID_PLANO` vêm assim da ANS. Pelo dicionário da ANS, o município do prestador é omitido quando o município teve um único prestador hospitalar no ano, e `ID_PLANO` é um número criado só para a divulgação, que não liga a outros sistemas da ANS. Os dados não trazem registro, nome ou CNPJ de operadora, nem CNES ou CNPJ de prestador.

Este repositório não publica nenhuma tabela por município, por plano ou por operadora.

## Como baixar

```bash
make download-release                       # baixa e confere o SHA-256
python scripts/download.py --source release # o mesmo, sem make
make verify-release                         # só confere arquivos já baixados
```

Destino: `$GLOSA_DATA_DIR/parquet/` (padrão `./data/parquet/`). O endereço dos assets pode ser trocado com `GLOSA_RELEASE_URL`.

Para partir dos arquivos originais da ANS (que podem ter mudado): `make download && make convert`.

## Licença e atribuição

Os dados de origem são da Agência Nacional de Saúde Suplementar (ANS), publicados no dados.gov.br sob licença Creative Commons Atribuição. O snapshot é redistribuído sob CC BY 4.0, com atribuição à ANS (`LICENSE-DATA.md`). A ANS não endossa este estudo.

---

**English.** This folder receives the data when you run `make download-release` or `make download`. The snapshot holds three parquet files with the full conversion of the 972 CSV files of the ANS TISS hospital data for 2025, edition dated 09/11/2026 on the server (sources, with SHA-256, in `manifest/MANIFESTO.csv`). It exists because ANS republishes and overwrites files. No row was removed, deduplicated or corrected. The only difference from `make convert` output is that the snapshot omits the three provenance columns added at conversion (`ARQ_UF`, `ARQ_ANOMES`, `ARQ_NOME`), which are not in the ANS CSV and are not used by any analysis. `CD_MUNICIPIO_BENEFICIARIO`, `CD_MUNICIPIO_PRESTADOR` and `ID_PLANO` come as published by ANS; per the ANS dictionary, the provider municipality is omitted when the municipality had a single hospital provider in the year, and `ID_PLANO` is a number created only for publication. This repository publishes no table by municipality, health plan or operator. License: source data by ANS (dados.gov.br, Creative Commons Attribution); snapshot redistributed under CC BY 4.0 with attribution to ANS.
