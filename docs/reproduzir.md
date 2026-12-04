# Como reproduzir e como citar

## Consulta rápida

O trecho abaixo, em SQL do DuckDB, lê os parquets direto do Release v1.0.0 e reproduz o total de internações e as três taxas, com a mesma regra de separação do estudo. São dois passos, porque a regra usa os itens (`det.parquet`). Rodado em 03/12/2026: `8004199 | 77.1 | 12.4 | 6.9`.

```sql
INSTALL httpfs; LOAD httpfs;

-- Passo 1. Internações com algum item cujo valor informado é 999 a 1.001 vezes o pago (regra R2 do estudo).
CREATE TABLE r2 AS
SELECT DISTINCT ID_EVENTO_ATENCAO_SAUDE AS id
FROM 'https://github.com/syneri-health/glosa-aberta/releases/download/v1.0.0/det.parquet'
WHERE VL_ITEM_EVENTO_PAGO > 0
  AND VL_ITEM_EVENTO_INFORMADO / VL_ITEM_EVENTO_PAGO BETWEEN 999 AND 1001;

-- Passo 2. Total de internações e as três taxas de glosa em valor (glosa / valor informado).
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

O resultado são 8.004.199 internações e taxas de 77,1% (bruto), 12,4% (sem as 23.902 internações (0,3%) com algum item cobrado cerca de mil vezes o valor pago) e 6,9% (com o corte de R$ 1 mi). Com os arquivos já baixados (`make download-release`), troque as URLs por `data/parquet/det.parquet` e `data/parquet/cons.parquet`.

## Como reproduzir

Requisitos: Python 3.12, `make`, cerca de 1 GB de download e memória para o DuckDB (os scripts usam até 12 GB; ajuste com `GLOSA_DUCKDB_MEMORY`).

```bash
make setup             # cria .venv com as versões fixadas
make download-release  # baixa o snapshot dos parquets e o PDA 057, conferindo SHA-256
make analyze figures   # grava results/tables e results/figures
make check-numbers     # confere os números principais contra expected/numbers.json
```

O snapshot (GitHub Release v1.0.0) é a cópia convertida dos arquivos da ANS de 09/11/2026 e garante os mesmos números. Para partir dos arquivos originais da ANS, que podem ter mudado: `make download && make convert` no lugar do segundo comando. A análise G (perfil CNES do município) e os rótulos TUSS pedem arquivos externos opcionais; sem eles, essas etapas são puladas com aviso. Detalhes em [`docs/metodo.md`](metodo.md) e [`data/README.md`](https://github.com/syneri-health/glosa-aberta/blob/main/data/README.md).

Sem instalar nada: o notebook [`notebooks/consulta-rapida.ipynb`](https://github.com/syneri-health/glosa-aberta/blob/main/notebooks/consulta-rapida.ipynb) abre no [Colab](https://colab.research.google.com/github/syneri-health/glosa-aberta/blob/main/notebooks/consulta-rapida.ipynb), baixa cerca de 840 MB do snapshot (`cons.parquet` e `det.parquet`; os três parquets somam cerca de 900 MB), confere o SHA-256 e reproduz a Consulta rápida.

## Como citar

Use o arquivo [`CITATION.cff`](https://github.com/syneri-health/glosa-aberta/blob/main/CITATION.cff) (o GitHub mostra o botão "Cite this repository"). O código e os dados têm DOIs próprios no Zenodo:

- **Relatório técnico** (PDF com estrutura de artigo, em [`paper/`](https://github.com/syneri-health/glosa-aberta/blob/main/paper/glosa-aberta_relatorio-tecnico_v1.0.pdf)): DOI reservado [10.5281/zenodo.24810890](https://doi.org/10.5281/zenodo.24810890), que passa a resolver quando o registro for publicado. É a forma preferida de citar o estudo.
- **Código** (todas as versões): [10.5281/zenodo.24808710](https://doi.org/10.5281/zenodo.24808710). Cada versão tem também um DOI próprio; a v1.0.2 é [10.5281/zenodo.24809768](https://doi.org/10.5281/zenodo.24809768).
- **Dados** (snapshot dos parquets, v1.0.0): DOI reservado [10.5281/zenodo.24808940](https://doi.org/10.5281/zenodo.24808940), que passa a resolver quando o registro for publicado. Até lá, o snapshot está no [Release v1.0.0](https://github.com/syneri-health/glosa-aberta/releases/tag/v1.0.0).

Em texto:

> César L. O que 8 milhões de internações dizem sobre glosa: estudo descritivo e reprodutível com os dados abertos do TISS hospitalar (ANS, 2025). Relatório técnico, versão 1.0. São Paulo: Syneri; 2026. doi:10.5281/zenodo.24810890.

Código e dados:

> César, Leandro. *glosa-aberta: an open, reproducible look at claim denials in Brazil's public TISS hospital data*. Versão 1.0.2, 2026. Zenodo. https://doi.org/10.5281/zenodo.24808710. Dados: César, Leandro. *glosa-aberta · snapshot dos dados do TISS hospitalar 2025 (ANS, republicação de 09/11/2026)*. Zenodo. https://doi.org/10.5281/zenodo.24808940. Fonte original: ANS, TISS hospitalar, eventos de 2025, republicação de 09/11/2026.

## Licenças

- Código: MIT ([`LICENSE`](https://github.com/syneri-health/glosa-aberta/blob/main/LICENSE)).
- Tabelas e figuras derivadas: CC BY 4.0, com atribuição à ANS ([`LICENSE-DATA.md`](https://github.com/syneri-health/glosa-aberta/blob/main/LICENSE-DATA.md)).
- Dados de origem: ANS, publicados no dados.gov.br sob Creative Commons Attribution.

