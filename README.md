# glosa-aberta

*An open, reproducible look at claim denials in Brazil's public TISS hospital data*

[![CI](https://github.com/syneri-health/glosa-aberta/actions/workflows/ci.yml/badge.svg)](https://github.com/syneri-health/glosa-aberta/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/syneri-health/glosa-aberta)](https://github.com/syneri-health/glosa-aberta/releases)
[![Código: MIT](https://img.shields.io/badge/c%C3%B3digo-MIT-blue)](LICENSE)
[![Dados: CC BY 4.0](https://img.shields.io/badge/dados-CC%20BY%204.0-lightgrey)](LICENSE-DATA.md)
[![Python 3.12](https://img.shields.io/badge/python-3.12-blue)](requirements.txt)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24808710.svg)](https://doi.org/10.5281/zenodo.24808710)
[![Relatório técnico](https://img.shields.io/badge/relat%C3%B3rio%20t%C3%A9cnico-10.5281%2Fzenodo.24810890-011E48)](https://doi.org/10.5281/zenodo.24810890)
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/syneri-health/glosa-aberta/blob/main/notebooks/consulta-rapida.ipynb)

[English version](README.en.md) · [Site de documentação](https://syneri-health.github.io/glosa-aberta/) · Leia o artigo que acompanha o estudo: [Artigo no LinkedIn](https://www.linkedin.com/pulse/o-que-8-milh%C3%B5es-de-interna%C3%A7%C3%B5es-dizem-sobre-glosa-e-n%C3%A3o-leandro-c%C3%A9sar-qjhnf)

![Gráfico de barras: a taxa de glosa em valor é 77,1% no dado bruto, 12,4% sem as 23.902 internações (0,3%) com algum item cobrado cerca de mil vezes o valor pago, 6,9% sem também as internações de R$ 1 milhão ou mais, e de 6,6% a 7,2% com cortes entre R$ 250 mil e R$ 5 milhões](results/figures/destaque_taxa-depende-do-tratamento.png)

*A taxa de glosa depende de como se trata o dado. Glosa dividida pelo valor cobrado, internações de 2025 no TISS aberto. A faixa de 6,6% a 7,2% mostra sensibilidade ao corte, não a taxa verdadeira. Fonte: ANS, dados abertos do TISS hospitalar, arquivos de 09/11/2026; 8.004.199 internações com eventos de janeiro a dezembro de 2025. Cortes definidos depois de ver os dados. Cobertura do TISS incompleta, não é estimativa nacional.*

Estudo aberto e reprodutível sobre glosa em 8 milhões de internações do TISS aberto da ANS, com eventos de 2025.

## Leitura

[Comece por aqui](#comece-por-aqui) · [A pergunta](#a-pergunta) · [Achados em 30 segundos](#achados-em-30-segundos) · [O que a ANS diz](#o-que-a-ans-diz-sobre-esses-dados) · [Consulta rápida](#consulta-rápida) · [Como reproduzir](#como-reproduzir) · [Como este estudo foi feito](#como-este-estudo-foi-feito) · [O que tem aqui](#o-que-tem-aqui) · [Como citar](#como-citar) · [Licenças](#licenças) · [Contato](#contato)

## Comece por aqui

- **Gestor, 5 minutos.** Leia os [achados em 30 segundos](#achados-em-30-segundos), o aviso de cobertura logo abaixo deles e os [limites de leitura](docs/limites.md#8-como-não-ler).
- **Cientista de dados.** [Reproduza](#como-reproduzir) com quatro comandos, confira os números com `make check-numbers` (origem de cada um em [`docs/resultados.md`](docs/resultados.md)) e, se algo não bater, abra uma [divergência de número](../../issues/new?template=divergencia-de-numero.yml).
- **Pesquisador ou jornalista.** Veja [como citar](#como-citar) e o que o estudo [não permite concluir](docs/limites.md). O [relatório completo](docs/relatorio.md) traz, em cada achado, o que não se pode concluir.

## A pergunta

Um executivo hospitalar pediu cinco coisas sobre glosa. Queria o volume e o ticket médio das contas pagas sem glosa e das pagas com glosa. Queria a curva ABC dos procedimentos glosados e a dos não glosados. E queria os mesmos números por tipo de estabelecimento e natureza jurídica do prestador. Este estudo responde ao pedido com o dado público da ANS: TISS hospitalar, eventos de janeiro a dezembro de 2025, 972 arquivos republicados em 09/11/2026, 8.004.199 internações. E mostra o que esse dado responde e o que não responde.

## Achados em 30 segundos

1. **No dado bruto, a taxa de glosa em valor é 77,1%.** É um achado de qualidade do dado, não uma taxa.
2. **23.902 internações (0,3%) com algum item cobrado cerca de mil vezes o valor pago.** Elas somam R$ 438,4 bi dos R$ 457,6 bi de glosa. Foram separadas, não corrigidas.
3. **Sem elas, 12,4%. Com cortes de valor extremo entre R$ 250 mil e R$ 5 mi, de 6,6% a 7,2%.** A faixa mostra sensibilidade ao corte, não a taxa verdadeira. Dentro dos 12,4%, 59,0% da glosa vem de 564 internações de R$ 1 mi ou mais com glosa de 99% ou mais. O perfil delas é compatível com o mesmo erro de escala, mas isso é inferência, não está provado.
4. **42,1% das internações têm alguma glosa.** Nas glosadas, a mediana da glosa é 4,7% do valor informado. 27,3% delas perdem menos de 1% e somam 0,3% do valor glosado.
5. **A mediana do valor informado é R$ 8.620 nas pagas com glosa e R$ 4.396 nas pagas sem glosa.** É descrição, não causa. Não dá para dizer que a conta é glosada por ser maior.
6. **A base não tem glosa por item, motivo da glosa, operadora, prestador nem origem da guia.** Por isso a curva ABC mostra onde está o valor cobrado, não onde está a glosa. E o recorte por tipo de estabelecimento só existe como aproximação pelo município, fraca e secundária.

> **Aviso.** A cobertura do TISS é incompleta e varia por operadora. Nada aqui é estimativa nacional de glosa, de perda ou de desempenho de operadora, hospital ou produto. A ANS marca os dados de 2025 como "em manutenção" no dados.gov.br, e eles podem ser republicados.

![Taxa de glosa em valor em cinco tratamentos do dado](results/figures/f1_qualidade_escala.png)

*Figura 1 (detalhe por tratamento do dado). Sem os valores extremos, a taxa de glosa em valor fica entre 6,6% e 7,2%; com eles, chega a 12,4% (e 77,1% no dado bruto). Barras: bruto, escopo painel, principal (sem as 23.902 internações (0,3%) com algum item cobrado cerca de mil vezes o valor pago), S1 (corte em R$ 1 mi) e a faixa de cortes de R$ 250 mil a R$ 5 mi. Fonte: ANS, dados abertos TISS hospitalar, republicação de 09/11/2026. Legendas completas em [`docs/legendas-figuras.md`](docs/legendas-figuras.md).*

## O que a ANS diz sobre esses dados

- No fórum do conjunto "Procedimentos Hospitalares por UF" no dados.gov.br, em 05/08/2026, a ANS declarou inconsistências em parte das informações financeiras de 2025 enviadas por algumas operadoras, como os valores atípicos em `VL_ITEM_EVENTO_INFORMADO`, e sugeriu filtrar valores fora do padrão. Essa resposta se refere à liberação de 18/06/2026, não à de 09/11/2026 usada aqui. O padrão relatado coincide com o medido (inferência).
- Na ficha técnica do Painel de Indicadores de Glosa (PDA 057), a ANS declara que não recebe o motivo da glosa.
- Pedido pela Lei de Acesso à Informação à ANS: protocolo 25072.075565/2026-75, registrado em 18/11/2026: **em andamento em 04/12/2026, prazo de resposta da ANS em 08/12/2026.** Pede tabulações por origem da guia, por grupo de procedimentos e por tipo de estabelecimento, o fundamento para não identificar operadoras no TISS aberto e a confirmação de que a ANS não recebe o motivo da glosa.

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

O snapshot (GitHub Release v1.0.0) é a cópia convertida dos arquivos da ANS de 09/11/2026 e garante os mesmos números. Para partir dos arquivos originais da ANS, que podem ter mudado: `make download && make convert` no lugar do segundo comando. A análise G (perfil CNES do município) e os rótulos TUSS pedem arquivos externos opcionais; sem eles, essas etapas são puladas com aviso. Detalhes em [`docs/metodo.md`](docs/metodo.md) e [`data/README.md`](data/README.md).

Sem instalar nada: o notebook [`notebooks/consulta-rapida.ipynb`](notebooks/consulta-rapida.ipynb) abre no [Colab](https://colab.research.google.com/github/syneri-health/glosa-aberta/blob/main/notebooks/consulta-rapida.ipynb), baixa cerca de 840 MB do snapshot (`cons.parquet` e `det.parquet`; os três parquets somam cerca de 900 MB), confere o SHA-256 e reproduz a Consulta rápida.

## Como este estudo foi feito

O estudo foi conduzido por Leandro César, das perguntas e definições à revisão final. A análise foi separada da conferência. Os dez números principais foram recalculados do zero num script à parte ([`review/recalculate.py`](review/recalculate.py)), escrito sem reaproveitar o código da análise, e chegaram aos mesmos valores. Depois, o relatório passou por uma leitura adversarial, feita para tentar derrubar as conclusões. Ela derrubou uma faixa proposta antes para a taxa em valor, e o texto foi corrigido (registro em [`docs/revisao.md`](docs/revisao.md)). Não houve revisão externa por pares. As regras de corte foram definidas depois de olhar os dados e não são pré-registro.

## O que tem aqui

| Caminho | Conteúdo |
|---|---|
| [`docs/relatorio.md`](docs/relatorio.md) | Relatório completo: cinco achados, respostas ao pedido e análises A a H |
| [`docs/resultados.md`](docs/resultados.md) | De onde vem cada número: tabela, script e conferência |
| [`docs/metodo.md`](docs/metodo.md) · [`docs/limites.md`](docs/limites.md) | Método, reprodução e limites de leitura |
| [`docs/revisao.md`](docs/revisao.md) · [`docs/leitura-adversarial.md`](docs/leitura-adversarial.md) | Recálculo à parte, leitura adversarial e reexecuções |
| [`docs/definicoes.md`](docs/definicoes.md) · [`docs/dicionario.md`](docs/dicionario.md) · [`docs/fundamento.md`](docs/fundamento.md) | Definições e emendas, dicionário de dados, fundamento da omissão de prestador e operadora |
| `analysis/` · `scripts/` · `review/` | Código da análise, da coleta e da conferência |
| `results/tables/` · `results/figures/` | 62 tabelas CSV, 5 figuras do estudo e a figura de destaque |
| [`paper/glosa-aberta_relatorio-tecnico_v1.0.pdf`](paper/glosa-aberta_relatorio-tecnico_v1.0.pdf) | Relatório técnico em PDF (12 páginas), com o fonte em Typst |
| [`notebooks/consulta-rapida.ipynb`](notebooks/consulta-rapida.ipynb) | Notebook que baixa o snapshot e reproduz a Consulta rápida |
| `manifest/MANIFESTO.csv` · `expected/numbers.json` | Arquivos de origem com SHA-256; números principais com tolerância |

Nenhuma tabela é publicada por município, por plano ou por operadora, e nenhum prestador é identificado.

## Como citar

Use o arquivo [`CITATION.cff`](CITATION.cff) (o GitHub mostra o botão "Cite this repository"). O código e os dados têm DOIs próprios no Zenodo:

- **Relatório técnico** (PDF com estrutura de artigo, em [`paper/`](paper/glosa-aberta_relatorio-tecnico_v1.0.pdf)): DOI [10.5281/zenodo.24810890](https://doi.org/10.5281/zenodo.24810890). É a forma preferida de citar o estudo.
- **Código** (todas as versões): [10.5281/zenodo.24808710](https://doi.org/10.5281/zenodo.24808710). Cada versão tem também um DOI próprio; a v1.0.2 é [10.5281/zenodo.24809768](https://doi.org/10.5281/zenodo.24809768).
- **Dados** (snapshot dos parquets, v1.0.0): DOI [10.5281/zenodo.24808940](https://doi.org/10.5281/zenodo.24808940). O mesmo snapshot também está no [Release v1.0.0](https://github.com/syneri-health/glosa-aberta/releases/tag/v1.0.0).

Em texto:

> César L. O que 8 milhões de internações dizem sobre glosa: estudo descritivo e reprodutível com os dados abertos do TISS hospitalar (ANS, 2025). Relatório técnico, versão 1.0. São Paulo: Syneri; 2026. doi:10.5281/zenodo.24810890.

Código e dados:

> César, Leandro. *glosa-aberta: an open, reproducible look at claim denials in Brazil's public TISS hospital data*. Versão 1.0.2, 2026. Zenodo. https://doi.org/10.5281/zenodo.24808710. Dados: César, Leandro. *glosa-aberta · snapshot dos dados do TISS hospitalar 2025 (ANS, republicação de 09/11/2026)*. Zenodo. https://doi.org/10.5281/zenodo.24808940. Fonte original: ANS, TISS hospitalar, eventos de 2025, republicação de 09/11/2026.

## Licenças

- Código: MIT ([`LICENSE`](LICENSE)).
- Tabelas e figuras derivadas: CC BY 4.0, com atribuição à ANS ([`LICENSE-DATA.md`](LICENSE-DATA.md)).
- Dados de origem: ANS, publicados no dados.gov.br sob Creative Commons Attribution.

## Contato

Dúvidas e divergências por [issues](../../issues/new/choose), com formulários para divergência de número e pergunta de método. Para reportar um número que não bate, veja [`CONTRIBUTING.md`](CONTRIBUTING.md). Questões de segurança ou de dado sensível vão pelo reporte privado ([`SECURITY.md`](SECURITY.md)). Convivência: [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md).
