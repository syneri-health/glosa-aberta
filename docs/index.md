# glosa-aberta · glosa em 8 milhões de internações do TISS (ANS, 2025)

*Atualizado em 04/12/2026.*

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24808710.svg)](https://doi.org/10.5281/zenodo.24808710) [![Relatório técnico](https://img.shields.io/badge/relat%C3%B3rio%20t%C3%A9cnico-10.5281%2Fzenodo.24810890-011E48)](https://doi.org/10.5281/zenodo.24810890)

Estudo aberto e reprodutível sobre glosa em 8 milhões de internações do TISS aberto da ANS, com eventos de 2025. Código, dados derivados e números conferíveis no [repositório](https://github.com/syneri-health/glosa-aberta); snapshot dos dados no [Release v1.0.0](https://github.com/syneri-health/glosa-aberta/releases/tag/v1.0.0). Leia o artigo que acompanha o estudo: [Artigo no LinkedIn](https://www.linkedin.com/pulse/o-que-8-milh%C3%B5es-de-interna%C3%A7%C3%B5es-dizem-sobre-glosa-e-n%C3%A3o-leandro-c%C3%A9sar-qjhnf).

![Gráfico de barras: a taxa de glosa em valor é 77,1% no dado bruto, 12,4% sem as 23.902 internações (0,3%) com algum item cobrado cerca de mil vezes o valor pago, 6,9% sem também as internações de R$ 1 milhão ou mais, e de 6,6% a 7,2% com cortes entre R$ 250 mil e R$ 5 milhões](assets/figures/destaque_taxa-depende-do-tratamento.png)

*A taxa de glosa depende de como se trata o dado. Glosa dividida pelo valor cobrado, internações de 2025 no TISS aberto. A faixa de 6,6% a 7,2% mostra sensibilidade ao corte, não a taxa verdadeira. Fonte: ANS, dados abertos do TISS hospitalar, arquivos de 09/11/2026; 8.004.199 internações com eventos de janeiro a dezembro de 2025. Cortes definidos depois de ver os dados. Cobertura do TISS incompleta, não é estimativa nacional.*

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

## O que a ANS diz sobre esses dados

- No fórum do conjunto "Procedimentos Hospitalares por UF" no dados.gov.br, em 05/08/2026, a ANS declarou inconsistências em parte das informações financeiras de 2025 enviadas por algumas operadoras, como os valores atípicos em `VL_ITEM_EVENTO_INFORMADO`, e sugeriu filtrar valores fora do padrão. Essa resposta se refere à liberação de 18/06/2026, não à de 09/11/2026 usada aqui. O padrão relatado coincide com o medido (inferência).
- Na ficha técnica do Painel de Indicadores de Glosa (PDA 057), a ANS declara que não recebe o motivo da glosa.
- Pedido pela Lei de Acesso à Informação à ANS: protocolo 25072.075565/2026-75, registrado em 18/11/2026: **em andamento em 04/12/2026, prazo de resposta da ANS em 08/12/2026.** Pede tabulações por origem da guia, por grupo de procedimentos e por tipo de estabelecimento, o fundamento para não identificar operadoras no TISS aberto e a confirmação de que a ANS não recebe o motivo da glosa.

## Para ler mais

- [Relatório completo](relatorio.md): cinco achados, respostas ao pedido e análises A a H.
- [Método](metodo.md) · [Limites](limites.md) · [Revisão](revisao.md) · [Leitura adversarial](leitura-adversarial.md)
- [Resultados: de onde vem cada número](resultados.md) · [Dicionário de dados](dicionario.md)
- [Como reproduzir e como citar](reproduzir.md)
