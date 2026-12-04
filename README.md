# glosa-aberta

*An open, reproducible look at claim denials in Brazil's public TISS hospital data*

[English version](README.en.md)

Estudo aberto e reprodutível sobre glosa em 8 milhões de internações do TISS aberto da ANS, com eventos de 2025.

**A pergunta.** Um executivo hospitalar pediu cinco coisas sobre glosa. Queria o volume e o ticket médio das contas pagas sem glosa e das pagas com glosa. Queria a curva ABC dos procedimentos glosados e a dos não glosados. E queria os mesmos números por tipo de estabelecimento e natureza jurídica do prestador. Este estudo responde ao pedido com o dado público da ANS: TISS hospitalar, eventos de janeiro a dezembro de 2025, 972 arquivos republicados em 09/11/2026, 8.004.199 internações. E mostra o que esse dado responde e o que não responde.

![Taxa de glosa em valor em cinco tratamentos do dado](results/figures/f1_qualidade_escala.png)

*Figura 1. Sem os valores extremos, a taxa de glosa em valor fica entre 6,6% e 7,2%; com eles, chega a 12,4% (e 77,1% no dado bruto). Barras: bruto, escopo painel, principal (sem as 23.902 internações com erro de escala), S1 (corte em R$ 1 mi) e a faixa de cortes de R$ 250 mil a R$ 5 mi. Fonte: ANS, dados abertos TISS hospitalar, republicação de 09/11/2026. Legendas completas em [`docs/legendas-figuras.md`](docs/legendas-figuras.md).*

## Achados em 30 segundos

1. **No dado bruto, a taxa de glosa em valor é 77,1%.** É um achado de qualidade do dado, não uma taxa.
2. **23.902 internações (0,3%) têm item com valor informado cerca de mil vezes o pago.** Elas somam R$ 438,4 bi dos R$ 457,6 bi de glosa. Foram separadas, não corrigidas.
3. **Sem elas, 12,4%. Com cortes de valor extremo entre R$ 250 mil e R$ 5 mi, de 6,6% a 7,2%.** A faixa mostra sensibilidade ao corte, não a taxa verdadeira. Dentro dos 12,4%, 59,0% da glosa vem de 564 internações de R$ 1 mi ou mais com glosa de 99% ou mais. O perfil delas é compatível com o mesmo erro de escala, mas isso é inferência, não está provado.
4. **42,1% das internações têm alguma glosa.** Nas glosadas, a mediana da glosa é 4,7% do valor informado. 27,3% delas perdem menos de 1% e somam 0,3% do valor glosado.
5. **A mediana do valor informado é R$ 8.620 nas pagas com glosa e R$ 4.396 nas pagas sem glosa.** É descrição, não causa. Não dá para dizer que a conta é glosada por ser maior.
6. **A base não tem glosa por item, motivo da glosa, operadora, prestador nem origem da guia.** Por isso a curva ABC mostra onde está o valor cobrado, não onde está a glosa. E o recorte por tipo de estabelecimento só existe como aproximação pelo município, fraca e secundária.

> **Aviso.** A cobertura do TISS é incompleta e varia por operadora. Nada aqui é estimativa nacional de glosa, de perda ou de desempenho de operadora, hospital ou produto. A ANS marca os dados de 2025 como "em manutenção" no dados.gov.br, e eles podem ser republicados.

## O que a ANS diz sobre esses dados

- No fórum do conjunto "Procedimentos Hospitalares por UF" no dados.gov.br, em 05/08/2026, a ANS declarou inconsistências em parte das informações financeiras de 2025 enviadas por algumas operadoras, como os valores atípicos em `VL_ITEM_EVENTO_INFORMADO`, e sugeriu filtrar valores fora do padrão. Essa resposta se refere à liberação de 18/06/2026, não à de 09/11/2026 usada aqui. O padrão relatado coincide com o medido (inferência).
- Na ficha técnica do Painel de Indicadores de Glosa (PDA 057), a ANS declara que não recebe o motivo da glosa.
- Pedido pela Lei de Acesso à Informação à ANS: protocolo 25072.075565/2026-75, registrado em 18/11/2026, prazo de resposta em 08/12/2026. **Em andamento.** Pede tabulações por origem da guia, por grupo de procedimentos e por tipo de estabelecimento, o fundamento para não identificar operadoras no TISS aberto e a confirmação de que a ANS não recebe o motivo da glosa.

## Como reproduzir

Requisitos: Python 3.12, `make`, cerca de 1 GB de download e memória para o DuckDB (os scripts usam até 12 GB; ajuste com `GLOSA_DUCKDB_MEMORY`).

```bash
make setup             # cria .venv com as versões fixadas
make download-release  # baixa o snapshot dos parquets e o PDA 057, conferindo SHA-256
make analyze figures   # grava results/tables e results/figures
make check-numbers     # confere os números principais contra expected/numbers.json
```

O snapshot (GitHub Release v1.0.0) é a cópia convertida dos arquivos da ANS de 09/11/2026 e garante os mesmos números. Para partir dos arquivos originais da ANS, que podem ter mudado: `make download && make convert` no lugar do segundo comando. A análise G (perfil CNES do município) e os rótulos TUSS pedem arquivos externos opcionais; sem eles, essas etapas são puladas com aviso. Detalhes em [`docs/metodo.md`](docs/metodo.md) e [`data/README.md`](data/README.md).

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
| `results/tables/` · `results/figures/` | 62 tabelas CSV e 5 figuras |
| `manifest/MANIFESTO.csv` · `expected/numbers.json` | Arquivos de origem com SHA-256; números principais com tolerância |

Nenhuma tabela é publicada por município, por plano ou por operadora, e nenhum prestador é identificado.

## Como citar

Use o arquivo [`CITATION.cff`](CITATION.cff) (o GitHub mostra o botão "Cite this repository"). Em texto:

> César, Leandro. *glosa-aberta: an open, reproducible look at claim denials in Brazil's public TISS hospital data*. Versão 1.0.0, 2026. https://github.com/syneri-health/glosa-aberta. Dados: ANS, TISS hospitalar, eventos de 2025, republicação de 09/11/2026.

## Licenças

- Código: MIT ([`LICENSE`](LICENSE)).
- Tabelas e figuras derivadas: CC BY 4.0, com atribuição à ANS ([`LICENSE-DATA.md`](LICENSE-DATA.md)).
- Dados de origem: ANS, publicados no dados.gov.br sob Creative Commons Attribution.

## Contato

Dúvidas e divergências por [issues](../../issues). Para reportar um número que não bate, veja [`CONTRIBUTING.md`](CONTRIBUTING.md).
